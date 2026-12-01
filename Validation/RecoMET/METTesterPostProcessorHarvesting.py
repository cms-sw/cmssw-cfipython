import FWCore.ParameterSet.Config as cms

def METTesterPostProcessorHarvesting(*args, **kwargs):
  mod = cms.EDProducer('METTesterPostProcessorHarvesting',
    runDir = cms.untracked.string('JetMET/METValidation/'),
    METTypeRECO = cms.InputTag('PfMetT1'),
    METTypeMiniAOD = cms.InputTag('slimmedMETs'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
