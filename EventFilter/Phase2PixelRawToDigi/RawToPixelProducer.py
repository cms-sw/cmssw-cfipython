import FWCore.ParameterSet.Config as cms

def RawToPixelProducer(*args, **kwargs):
  mod = cms.EDProducer('RawToPixelProducer',
    fedRawDataCollection = cms.InputTag('rawDataCollector'),
    dropTot = cms.bool(False),
    handleGapPixels = cms.string('DROP'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
