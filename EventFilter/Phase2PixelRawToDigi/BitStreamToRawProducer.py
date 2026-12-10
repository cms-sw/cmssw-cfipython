import FWCore.ParameterSet.Config as cms

def BitStreamToRawProducer(*args, **kwargs):
  mod = cms.EDProducer('BitStreamToRawProducer',
    Phase2ITChipBitStream = cms.InputTag('PixelQCoreProducer'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
