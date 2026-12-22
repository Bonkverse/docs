import unittest
from staging import digest
from private_candidate import inspect_candidate

class PrivateCandidateTests(unittest.TestCase):
    def setUp(self):
        self.sources={'original':b'original synthetic example','readable':b'readable synthetic example'}
        self.packet=dict(schema_version=1,edition='fixture-v1',research_commit='a'*40,status='candidate',
            artifacts=[dict(id=k,variant=k,sha256=digest(v)) for k,v in self.sources.items()],
            evidence=[dict(id=k,artifact=k,start_byte=0,end_byte=len(v),sha256=digest(v)) for k,v in self.sources.items()],
            claims=[
                dict(id='observed',kind='observed',statement='synthetic observation',units='units',
                     conditions='fixture',evidence_ids=['original','readable'],premises=[],derivation=None),
                dict(id='derived',kind='derived',statement='synthetic derivation',units='units',
                     conditions='fixture',evidence_ids=[],premises=['observed'],derivation='fixture math')])
    def test_valid_candidate_not_approval(self):
        report=inspect_candidate(self.packet,self.sources)
        self.assertEqual(report['claims'],2)
        self.assertTrue(report['review_required'])
        self.assertFalse(report['publication_authorized'])
    def test_tampered_source(self):
        with self.assertRaisesRegex(ValueError,'source hash mismatch'):
            inspect_candidate(self.packet,dict(self.sources,original=b'changed'))
    def test_tampered_span(self):
        self.packet['evidence'][0]['sha256']='a'*64
        with self.assertRaisesRegex(ValueError,'range hash'):
            inspect_candidate(self.packet,self.sources)
    def test_invalid_range(self):
        self.packet['evidence'][0]['end_byte']=999
        with self.assertRaisesRegex(ValueError,'out of bounds'):
            inspect_candidate(self.packet,self.sources)
    def test_missing_original_support(self):
        self.packet['claims'][0]['evidence_ids']=['readable']
        with self.assertRaisesRegex(ValueError,'both variants'):
            inspect_candidate(self.packet,self.sources)
    def test_missing_premise(self):
        self.packet['claims'][1]['premises']=['missing']
        with self.assertRaisesRegex(ValueError,'missing or cyclic'):
            inspect_candidate(self.packet,self.sources)
    def test_cycle(self):
        self.packet['claims'][1]['premises']=['derived']
        with self.assertRaisesRegex(ValueError,'missing or cyclic'):
            inspect_candidate(self.packet,self.sources)
    def test_unknown_field(self):
        self.packet['claims'][0]['raw_source']='private'
        with self.assertRaisesRegex(ValueError,'invalid claim'):
            inspect_candidate(self.packet,self.sources)
    def test_status_cannot_be_approved(self):
        self.packet['status']='approved'
        with self.assertRaisesRegex(ValueError,'invalid private candidate'):
            inspect_candidate(self.packet,self.sources)
