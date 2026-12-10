import FWCore.ParameterSet.Config as cms

def Phase2ITElinkAnalyzer(*args, **kwargs):
  mod = cms.EDAnalyzer('Phase2ITElinkAnalyzer',
    auroraBitStream = cms.InputTag('BitStreamToAuroraProducer'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
