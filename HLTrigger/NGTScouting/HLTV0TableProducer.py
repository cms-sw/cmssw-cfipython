import FWCore.ParameterSet.Config as cms

def HLTV0TableProducer(*args, **kwargs):
  mod = cms.EDProducer('HLTV0TableProducer',
    skipNonExistingSrc = cms.bool(False),
    src = cms.InputTag('hltGeneralV0Candidates', 'Kshort'),
    beamSpot = cms.InputTag('hltOnlineBeamSpot'),
    primaryVertices = cms.InputTag('hltOfflinePrimaryVertices'),
    name = cms.string('hltKshort'),
    doc = cms.string('HLT K0s candidates'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
