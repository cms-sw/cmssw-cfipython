import FWCore.ParameterSet.Config as cms

def alpaka_serial_sync_HGCalSimHitAccumulator(*args, **kwargs):
  mod = cms.EDProducer('alpaka_serial_sync::HGCalSimHitAccumulator',
    g4HitsDets = cms.required.vint32,
    g4Hits = cms.required.VInputTag,
    g4TOFDelays = cms.required.vdouble,
    indexingSource = cms.required.ESInputTag,
    cellMappingSource = cms.required.ESInputTag,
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
