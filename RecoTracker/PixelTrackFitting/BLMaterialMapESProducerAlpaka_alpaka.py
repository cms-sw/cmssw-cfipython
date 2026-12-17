import FWCore.ParameterSet.Config as cms

def BLMaterialMapESProducerAlpaka_alpaka(*args, **kwargs):
  mod = cms.ESProducer('BLMaterialMapESProducerAlpaka@alpaka',
    indexFile = cms.FileInPath('RecoTracker/PixelSeeding/data/BLMaterialMap/BLMaterialMap.index'),
    appendToDataLabel = cms.string(''),
    alpaka = cms.untracked.PSet(
      backend = cms.untracked.string(''),
      synchronize = cms.optional.untracked.bool
    )
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
