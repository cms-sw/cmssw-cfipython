import FWCore.ParameterSet.Config as cms

def PixelToBitStreamProducer(*args, **kwargs):
  mod = cms.EDProducer('PixelToBitStreamProducer',
    src = cms.InputTag('generalTracks'),
    siPixelDigi = cms.InputTag('simSiPixelDigis', 'Pixel'),
    dropTot = cms.bool(False),
    handleGapPixels = cms.string('AGGREGATE'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
