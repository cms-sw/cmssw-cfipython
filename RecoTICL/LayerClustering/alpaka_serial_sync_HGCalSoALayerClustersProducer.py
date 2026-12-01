import FWCore.ParameterSet.Config as cms

def alpaka_serial_sync_HGCalSoALayerClustersProducer(*args, **kwargs):
  mod = cms.EDProducer('alpaka_serial_sync::HGCalSoALayerClustersProducer',
    hgcalRecHitsLayerClustersSoA = cms.InputTag('TO BE DEFINED'),
    hgcalRecHitsSoA = cms.InputTag('TO BE DEFINED'),
    thresholdW0 = cms.float(2.9),
    positionDeltaRho2 = cms.float(1.69),
    detector = cms.string('EE'),
    nHitsTime = cms.uint32(3),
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
