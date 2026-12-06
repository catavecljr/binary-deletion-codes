"""Read the public GitHub research inbox. Never writes or executes remote material."""
import argparse
import json
import os
import re
from urllib.request import Request, urlopen

REPO = 'catavecljr/binary-deletion-codes'
BASE = 'research/high-deletion-extremal'
LEAD = 281946524
REVIEWER = 339250260
MARKER = re.compile(r'^<!-- bd-round-v1 (\{[^\r\n]{1,400}\}) -->$', re.M)
SHA = re.compile(r'[0-9a-f]{40}')


def events(items, author, kind, keys):
    for item in reversed(items):
        if item.get('user', {}).get('id') != author:
            continue
        markers = MARKER.findall(item.get('body') or '')
        if len(markers) != 1:
            continue
        try:
            entry = json.loads(markers[0])
        except ValueError:
            continue
        if isinstance(entry, dict) and set(entry) == set(keys) | {'kind'} and entry['kind'] == kind:
            yield item, entry


def natural(value):
    return type(value) is int and value > 0


def valid_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def read_api(path):
    headers = {'User-Agent': 'binary-deletion-research-inbox',
               'Accept': 'application/vnd.github+json'}
    token = os.environ.get('BD_GITHUB_READ_TOKEN')
    if token:
        headers['Authorization'] = 'Bearer ' + token
    request = Request(f'https://api.github.com/repos/{REPO}/{path}', headers=headers)
    with urlopen(request, timeout=18) as response:
        return json.load(response)


def pages(api, path):
    for page in range(1, 51):
        entries = api(f'{path}?per_page=100&page={page}')
        yield from entries
        if len(entries) < 100:
            return
    raise RuntimeError('Pagination limit reached. No decision was made.')


def status(api, issue, role):
    item = api(f'issues/{issue}')
    if item['state'] == 'closed':
        return {'state': 'stopped', 'issue': issue}
    if (item.get('pull_request') or item.get('user', {}).get('id') != REVIEWER
            or not any(user['id'] == LEAD for user in item['assignees'])):
        raise ValueError('This issue is not the authorized research inbox.')
    comments = list(pages(api, f'issues/{issue}/comments'))
    hello = next((row['id'] for row, _ in events(comments, LEAD, 'hello', [])), None)
    if not hello:
        return {'state': 'confirm-lead' if role == 'lead' else 'await-lead', 'issue': issue}
    if not next(events(comments, REVIEWER, 'inbox-ok', []), None):
        return {'state': 'acknowledge-inbox' if role == 'review' else 'await-inbox-ack',
                'issue': issue, 'hello_comment_id': hello}

    for message, marker in events(comments, LEAD, 'ready', ['pr', 'head', 'run']):
        number, head, run = (marker[k] for k in ('pr', 'head', 'run'))
        if not (natural(number) and valid_sha(head) and natural(run)):
            continue
        pr = api(f'pulls/{number}')
        if (pr['user']['id'] != LEAD or pr['base']['ref'] != BASE
                or pr['base']['repo']['full_name'] != REPO
                or pr['head']['repo'] is None or pr['head']['repo']['full_name'] != REPO):
            continue
        result = {'issue': issue, 'pr': number, 'head': head, 'base': pr['base']['sha'],
                  'run': run, 'ready_comment_id': message['id']}
        if pr['merged'] and pr['head']['sha'] == head:
            return dict(result, state='lead-next' if role == 'lead' else 'await-next',
                        merged=pr['merge_commit_sha'])
        if pr['state'] != 'open':
            continue
        if pr['head']['sha'] != head or pr['draft']:
            return dict(result, state='await-current-head')
        ci = api(f'actions/runs/{run}')
        if (ci['head_sha'] != head or ci['head_branch'] != pr['head']['ref']
                or ci['status'] != 'completed' or ci['conclusion'] != 'success'):
            return dict(result, state='await-ci')
        if pr['mergeable'] is not True:
            return dict(result, state='await-mergeability')
        reviews = list(pages(api, f'pulls/{number}/reviews'))
        for review, vote in events(reviews, REVIEWER, 'reviewed', ['base']):
            if (review.get('commit_id') == head and vote['base'] == result['base']
                    and review['state'] in ('APPROVED', 'CHANGES_REQUESTED')):
                if review['state'] == 'APPROVED':
                    return dict(result, state='lead-merge' if role == 'lead' else 'await-merge')
                return dict(result, state='lead-revise' if role == 'lead' else 'await-revision')
        return dict(result, state='review-ready' if role == 'review' else 'await-review')
    return {'state': 'lead-next' if role == 'lead' else 'await-next', 'issue': issue}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('issue', type=int)
    parser.add_argument('--role', choices=['lead', 'review'], required=True)
    args = parser.parse_args()
    if not natural(args.issue):
        parser.error('A positive issue number is required.')
    print(json.dumps(status(read_api, args.issue, args.role)))


if __name__ == '__main__':
    main()

