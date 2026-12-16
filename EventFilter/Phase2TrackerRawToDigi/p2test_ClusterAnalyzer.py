import FWCore.ParameterSet.Config as cms

def p2test_ClusterAnalyzer(*args, **kwargs):
  mod = cms.EDAnalyzer('p2test::ClusterAnalyzer',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
