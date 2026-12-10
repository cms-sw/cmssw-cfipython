import FWCore.ParameterSet.Config as cms

def PFJetPostProcessor(*args, **kwargs):
  mod = cms.EDProducer('PFJetPostProcessor',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
