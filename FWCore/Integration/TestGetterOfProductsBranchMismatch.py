import FWCore.ParameterSet.Config as cms

def TestGetterOfProductsBranchMismatch(*args, **kwargs):
  mod = cms.EDAnalyzer('TestGetterOfProductsBranchMismatch',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
