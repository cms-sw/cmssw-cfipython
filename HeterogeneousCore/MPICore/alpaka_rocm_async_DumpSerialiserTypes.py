import FWCore.ParameterSet.Config as cms

def alpaka_rocm_async_DumpSerialiserTypes(*args, **kwargs):
  mod = cms.EDAnalyzer('alpaka_rocm_async::DumpSerialiserTypes',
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
