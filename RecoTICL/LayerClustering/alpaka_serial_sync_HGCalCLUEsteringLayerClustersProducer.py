import FWCore.ParameterSet.Config as cms

def alpaka_serial_sync_HGCalCLUEsteringLayerClustersProducer(*args, **kwargs):
  mod = cms.EDProducer('alpaka_serial_sync::HGCalCLUEsteringLayerClustersProducer',
    hgcalRecHitsSoA = cms.InputTag('TO BE DEFINED'),
    detector = cms.string('EE'),
    deltac = cms.float(1.3),
    kappa = cms.float(9),
    outlierDeltaFactor = cms.float(2),
    extremesFromGeometry = cms.bool(False),
    ticlGeom = cms.ESInputTag('', ''),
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
