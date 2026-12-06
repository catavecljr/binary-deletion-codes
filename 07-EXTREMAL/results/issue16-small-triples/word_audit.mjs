// Audit literal witnesses independently of the word-order SAT model and prefix-DP checker.
// node word_audit.mjs 3 11 20202021111 01010012222 12121120000
// python -B witnesses.py | node word_audit.mjs
import {readFileSync} from 'node:fs';

function assert(check, message) {
  if (!check) throw new Error(message);
}

function decode(word, q) {
  // Strings use the core solver's character code 48+i. Integer arrays also work.
  const letters = typeof word === 'string' ? Array.from(word, ch => ch.codePointAt(0)-48) : word;
  assert(Array.isArray(letters), 'a word must be a string or a list of integer labels');
  assert(letters.every(x => Number.isSafeInteger(x) && x >= 0 && x < q), 'letter outside the prescribed alphabet');
  return letters;
}

function lcsByPositions(left, right) {
  const positions = new Map();
  for (let j=0; j<right.length; ++j) {
    if (!positions.has(right[j])) positions.set(right[j], []);
    positions.get(right[j]).push(j);
  }
  // Emit matches for each left position in decreasing right-index order. A
  // strictly increasing subsequence of the index stream uses both positions once.
  const tails = [];
  for (const ch of left) {
    const matches = positions.get(ch) ?? [];
    for (let j=matches.length-1; j>=0; --j) {
      const at = matches[j];
      let lo=0, hi=tails.length;
      while (lo<hi) {
        const mid = Math.floor((lo+hi)/2);
        if (tails[mid] < at) lo=mid+1;
        else hi=mid;
      }
      tails[lo]=at;
    }
  }
  return tails.length;
}

function fiveByIndex(word, q) {
  // Enumerate every increasing tuple of five literal source positions. Equal
  // length strings have unique base-q codes, including strings starting with zero.
  const found = new Set();
  const digits = word.map(x => BigInt(x));
  const base = BigInt(q);
  function visit(start, remaining, code) {
    if (remaining===0) {
      found.add(code);
      return;
    }
    for (let j=start; j<=word.length-remaining; ++j) visit(j+1,remaining-1,base*code+digits[j]);
  }
  visit(0,5,0n);
  return found;
}

function audit(entry) {
  const supplied = entry.full_words ?? entry.words;
  assert(Array.isArray(supplied) && supplied.length===3, 'expected exactly three words');
  const text = entry.full_words ? entry.profile : entry.canonical_dense ?? entry.profile;
  const profile = text === undefined ? null : text.trim().split(/\s+/);
  const q = entry.q ?? profile?.length;
  assert(Number.isSafeInteger(q) && q>0, 'expected a positive alphabet size');
  const words = supplied.map(w => decode(w,q));
  const lengths = words.map(w => w.length);
  if (entry.n !== undefined) {
    assert(Number.isSafeInteger(entry.n) && entry.n>=0 && lengths.every(n => n===entry.n), 'incorrect common length');
  }
  const count = words.map(w => {
    const tally = new Map();
    for (const x of w) tally.set(x,1+(tally.get(x) ?? 0));
    assert([...tally.values()].every(v => v<=4), 'multiplicity exceeds four');
    return tally;
  });
  if (profile) {
    assert(profile.length===q && profile.every(x => /^[0-4]{3}$/.test(x)), 'invalid multiplicity profile');
    profile.forEach((column,index) => {
      assert(count.map(freq => freq.get(index) ?? 0).join('')===column, `multiplicity mismatch at column ${index}`);
    });
  }
  const shadows = words.map(w => fiveByIndex(w,q));
  const lcs=[], commonFives=[];
  for (const [i,j] of [[0,1],[0,2],[1,2]]) {
    lcs.push(lcsByPositions(words[i],words[j]));
    let shared=0;
    for (const code of shadows[i]) shared+=Number(shadows[j].has(code));
    commonFives.push(shared);
  }
  assert(lcs.every((n,i) => (n<=4)===(commonFives[i]===0)), 'the two independent LCS tests disagree');
  assert(lcs.every(n => n<=4), `LCS exceeds four, pair lengths ${lcs.join(',')}`);
  return {q,lengths,maximum_multiplicities:count.map(freq => Math.max(0,...freq.values())),
    pair_lcs:lcs,distinct_fives:shadows.map(s => s.size),common_fives:commonFives};
}

const args=process.argv.slice(2);
let inputs;
if (args.length===5) {
  inputs=[{q:Number(args[0]),n:Number(args[1]),words:args.slice(2)}];
} else {
  assert(args.length===0 || (args.length===2 && args[0]==='--jsonl'),
    'use Q N WORD1 WORD2 WORD3, --jsonl PATH, or JSON lines on standard input');
  const contents=readFileSync(args.length ? args[1] : 0,'utf8').replace(/^\uFEFF/,'');
  inputs=contents.split(/\r?\n/).filter(line => line.trim()).map(line => JSON.parse(line));
}
let audited=0;
for (const [index,entry] of inputs.entries()) {
  if (entry.status==='UNSAT' || entry.status==='UNKNOWN') continue;
  console.log(JSON.stringify({record:index,...audit(entry)}));
  ++audited;
}
assert(audited>0,'input contains no positive word witness');
