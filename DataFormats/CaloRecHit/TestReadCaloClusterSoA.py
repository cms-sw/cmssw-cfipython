import FWCore.ParameterSet.Config as cms

def TestReadCaloClusterSoA(*args, **kwargs):
  mod = cms.EDAnalyzer('TestReadCaloClusterSoA',
    source = cms.InputTag('writer'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
