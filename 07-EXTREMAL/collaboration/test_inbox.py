import unittest
from copy import deepcopy
from inbox import BASE, LEAD, REPO, REVIEWER, status

HEAD = 'a'*40
START = 'b'*40

def comment(author, payload, number=1):
    return dict(user={'id': author}, body=f'<!-- bd-round-v1 {payload} -->', id=number)


class Routing(unittest.TestCase):
    def setUp(self):
        self.issue = dict(state='open', user={'id': REVIEWER}, assignees=[{'id': LEAD}])
        self.pr = dict(user={'id': LEAD}, state='open', draft=False, mergeable=True,
                       merged=False, merge_commit_sha=None,
                       head={'sha': HEAD, 'ref': 'collab/next', 'repo': {'full_name': REPO}},
                       base={'sha': START, 'ref': BASE, 'repo': {'full_name': REPO}})
        self.run = dict(head_sha=HEAD, head_branch='collab/next', status='completed',
                        conclusion='success')
        self.comments = [comment(LEAD, '{"kind":"hello"}'),
                         comment(REVIEWER, '{"kind":"inbox-ok"}', 2),
                         comment(LEAD, f'{{"kind":"ready","pr":15,"head":"{HEAD}","run":2}}', 3)]
        self.reviews = []

    def api(self, key):
        return deepcopy({'issues/16': self.issue,
                         'issues/16/comments?per_page=100&page=1': self.comments,
                         'pulls/15': self.pr, 'actions/runs/2': self.run,
                         'pulls/15/reviews?per_page=100&page=1': self.reviews}[key])

    def state(self, role):
        return status(self.api, 16, role)['state']

    def vote(self, decision):
        return dict(comment(REVIEWER, f'{{"kind":"reviewed","base":"{START}"}}'),
                    state=decision, commit_id=HEAD)

    def test_full_round(self):
        self.assertEqual(self.state('review'), 'review-ready')
        self.reviews.append(self.vote('CHANGES_REQUESTED'))
        self.assertEqual(self.state('lead'), 'lead-revise')
        self.reviews.append(self.vote('APPROVED'))
        self.assertEqual(self.state('lead'), 'lead-merge')
        self.assertEqual(self.state('review'), 'await-merge')
        self.pr.update(state='closed', merged=True, merge_commit_sha='c'*40)
        self.assertEqual(self.state('lead'), 'lead-next')
        self.issue['state'] = 'closed'
        self.assertEqual(self.state('lead'), 'stopped')

    def test_current_versions_only(self):
        self.reviews.append(self.vote('APPROVED'))
        self.pr['base']['sha'] = 'c'*40
        self.assertEqual(self.state('review'), 'review-ready')
        self.run['head_sha'] = 'c'*40
        self.assertEqual(self.state('lead'), 'await-ci')
        self.pr['head']['sha'] = 'c'*40
        self.assertEqual(self.state('review'), 'await-current-head')

    def test_foreign_comments_and_bootstrap(self):
        self.comments[0]['user']['id'] = 17
        self.assertEqual(self.state('lead'), 'confirm-lead')
        self.comments[0]['user']['id'] = LEAD
        ack = self.comments.pop(1)
        self.assertEqual(self.state('review'), 'acknowledge-inbox')
        self.comments.append(ack)
        self.comments[1]['user']['id'] = 17
        self.assertEqual(self.state('review'), 'await-next')

if __name__ == '__main__':
    unittest.main()

