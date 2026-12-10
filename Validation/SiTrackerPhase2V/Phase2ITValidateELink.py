import FWCore.ParameterSet.Config as cms

def Phase2ITValidateELink(*args, **kwargs):
  mod = cms.EDProducer('Phase2ITValidateELink',
    auroraBitStream = cms.InputTag('BitStreamToAuroraProducer'),
    scaleTBPX = cms.untracked.double(1),
    scaleTFPX = cms.untracked.double(1),
    scaleTEPX = cms.untracked.double(1),
    trigger_rate = cms.untracked.double(750000),
    elink_bandwidth = cms.untracked.double(1280000000),
    folder = cms.untracked.string('InnerTrackerV/ELink'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
