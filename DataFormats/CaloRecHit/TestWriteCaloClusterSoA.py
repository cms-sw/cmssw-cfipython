import FWCore.ParameterSet.Config as cms

def TestWriteCaloClusterSoA(*args, **kwargs):
  mod = cms.EDProducer('TestWriteCaloClusterSoA',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
