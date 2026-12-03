import FWCore.ParameterSet.Config as cms

def alpaka_serial_sync_HGCalDigitizerProducer(*args, **kwargs):
  mod = cms.EDProducer('alpaka_serial_sync::HGCalDigitizerProducer',
    g4HitsAcc = cms.InputTag('hgcalDigis', 'DIGI', 'TEST'),
    ageingConds = cms.ESInputTag('', ''),
    denseIndexer = cms.ESInputTag('', ''),
    cellInfo = cms.ESInputTag('', ''),
    produceExtra = cms.bool(True),
    n_blocks = cms.int32(-1),
    n_threads = cms.int32(-1),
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
