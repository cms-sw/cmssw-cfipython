import FWCore.ParameterSet.Config as cms

def BLMaterialMapFingerprintDump(*args, **kwargs):
  mod = cms.EDAnalyzer('BLMaterialMapFingerprintDump',
    out = cms.required.untracked.string,
    dumpPositions = cms.untracked.bool(False),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
