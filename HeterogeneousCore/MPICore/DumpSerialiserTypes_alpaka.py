import FWCore.ParameterSet.Config as cms

def DumpSerialiserTypes_alpaka(*args, **kwargs):
  mod = cms.EDAnalyzer('DumpSerialiserTypes@alpaka',
    outputFile = cms.string('serialiser_types.json'),
    mightGet = cms.optional.untracked.vstring,
    alpaka = cms.untracked.PSet(
      backend = cms.untracked.string(''),
      synchronize = cms.optional.untracked.bool
    )
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
