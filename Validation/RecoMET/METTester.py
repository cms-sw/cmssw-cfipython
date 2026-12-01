import FWCore.ParameterSet.Config as cms

def METTester(*args, **kwargs):
  mod = cms.EDProducer('METTester',
    runDir = cms.untracked.string('JetMET/METValidation/'),
    outFolder = cms.untracked.string(''),
    primaryVertices = cms.InputTag('PixelVertices'),
    inputMETLabel = cms.string('pfMet'),
    inputMHTLabel = cms.string(''),
    lightMode = cms.bool(False),
    genWDecayPdgIds = cms.vint32(),
    genParticles = cms.InputTag('genParticles'),
    METType = cms.untracked.string('pf'),
    genMetTrueLabel = cms.string('genMetTrue'),
    genMetCaloLabel = cms.string('genMetCalo'),
    genMhtLabel = cms.string('genMht'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
