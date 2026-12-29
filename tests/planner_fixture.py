"""Synthetic transport with real cached-request and closed-receipt validation."""
from machinery.study import Arm, REASONING_EFFORT
from machinery.study_common import digest, write


class PlannerFixture(Arm):
    def __init__(self, root, p, state=None):
        self.root, self.p = root, p
        self.s = state if state is not None else {
            'reservations': {}, 'receipts': [], 'counted_jobs': [], 'receipt_hashes': {},
            'active': None, 'active_intent': None}

    def respond(self, key, req, workspace, payload):
        job = self.root/'jobs'/key
        identity = dict(request_id=key, role='proposer', model=self.p['model'],
                        reasoning_effort=REASONING_EFFORT)
        write(job/'request.json', {**req, **identity})
        write(job/'spec.json', dict(**identity, readonly=True, workspace=str(workspace),
              seconds=self.p['call_seconds'], transport=self.p['transport']))
        write(job/'final.json', dict(payload_json=payload))
        result = dict(**identity, outcome='completed', returncode=0, payload=payload,
                      before={}, after={}, elapsed_seconds=0, resources={'termination_cause': None})
        write(job/'receipt.json', result)
        self.s['reservations']['call-'+key] = self.p['call_seconds']
        self.s['receipts'].append(str(job))
        self.s['counted_jobs'].append(key)
        self.s['receipt_hashes'][str(job)] = digest(result)
        return result
