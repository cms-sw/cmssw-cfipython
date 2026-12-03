import FWCore.ParameterSet.Config as cms

def HLTV0TruthTableProducer(*args, **kwargs):
  mod = cms.EDProducer('HLTV0TruthTableProducer',
    genParticles = cms.InputTag('genParticles'),
    trackingParticles = cms.InputTag('mix', 'MergedTrackTruth'),
    simToReco = cms.InputTag('tpToHltGeneralTrackAssociation'),
    beamSpot = cms.InputTag('hltOnlineBeamSpot'),
    kshorts = cms.InputTag('hltGeneralV0Candidates', 'Kshort'),
    lambdas = cms.InputTag('hltGeneralV0Candidates', 'Lambda'),
    maxDeltaR = cms.double(0.05),
    maxRelDeltaPt = cms.double(0.1),
    name = cms.string('hltGenV0'),
    doc = cms.string('generated K0s and Lambda with their daughters and HLT reconstruction status'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
