import FWCore.ParameterSet.Config as cms

def BitStreamToAuroraProducer(*args, **kwargs):
  mod = cms.EDProducer('BitStreamToAuroraProducer',
    Phase2ITChipBitStream = cms.InputTag('Phase2ITQCoreProducer'),
    eventsPerStream = cms.uint32(16),
    serviceBlockInterval = cms.uint32(50),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
