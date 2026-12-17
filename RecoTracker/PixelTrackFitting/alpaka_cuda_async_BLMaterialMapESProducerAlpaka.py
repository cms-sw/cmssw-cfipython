import FWCore.ParameterSet.Config as cms

def alpaka_cuda_async_BLMaterialMapESProducerAlpaka(*args, **kwargs):
  mod = cms.ESProducer('alpaka_cuda_async::BLMaterialMapESProducerAlpaka',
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
