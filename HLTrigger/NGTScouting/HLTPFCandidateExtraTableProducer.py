import FWCore.ParameterSet.Config as cms

def HLTPFCandidateExtraTableProducer(*args, **kwargs):
  mod = cms.EDProducer('HLTPFCandidateExtraTableProducer',
    tableName = cms.string('hltPFCandidate'),
    src = cms.InputTag('hltParticleFlowTmp'),
    tracks = cms.InputTag('hltGeneralTracks'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
