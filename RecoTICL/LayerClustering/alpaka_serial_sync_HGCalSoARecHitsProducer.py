import FWCore.ParameterSet.Config as cms

def alpaka_serial_sync_HGCalSoARecHitsProducer(*args, **kwargs):
  mod = cms.EDProducer('alpaka_serial_sync::HGCalSoARecHitsProducer',
    ticlGeom = cms.ESInputTag('', ''),
    detector = cms.string('EE'),
    recHits = cms.InputTag('HGCalRecHit', 'HGCEERecHits'),
    maxNumberOfThickIndices = cms.uint32(6),
    fcPerEle = cms.float(0.000160205062),
    fcPerMip = cms.required.vfloat,
    thicknessCorrection = cms.required.vfloat,
    noises = cms.required.vfloat,
    dEdXweights = cms.required.vfloat,
    noiseMip = cms.PSet(
      scaleByDose = cms.bool(False),
      scaleByDoseAlgo = cms.uint32(0),
      scaleByDoseFactor = cms.double(1),
      doseMap = cms.string(''),
      sipmMap = cms.string(''),
      referenceIdark = cms.double(-1),
      referenceXtalk = cms.double(-1),
      noise_MIP = cms.double(0.01)
    ),
    sciThicknessCorrection = cms.double(1),
    ecut = cms.float(3),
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
