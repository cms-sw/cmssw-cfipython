import FWCore.ParameterSet.Config as cms

def edmtest_pool_TransitionValueProducer(*args, **kwargs):
  mod = cms.EDProducer('edmtest::pool::TransitionValueProducer',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
