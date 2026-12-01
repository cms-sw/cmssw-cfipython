import FWCore.ParameterSet.Config as cms

def TestLegacyLayerClustersSource(*args, **kwargs):
  mod = cms.EDProducer('TestLegacyLayerClustersSource',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
