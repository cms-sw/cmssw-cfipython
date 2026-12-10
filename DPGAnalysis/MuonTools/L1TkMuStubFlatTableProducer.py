import FWCore.ParameterSet.Config as cms

def L1TkMuStubFlatTableProducer(*args, **kwargs):
  mod = cms.EDProducer('L1TkMuStubFlatTableProducer',
    src = cms.InputTag('l1tTkMuonsGmt'),
    name = cms.string('L1TkMuStub'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
