import FWCore.ParameterSet.Config as cms

def TruthParticleFlatTableProducer(*args, **kwargs):
  mod = cms.EDProducer('TruthParticleFlatTableProducer',
    src = cms.InputTag('truthLogicalGraphProducer'),
    hitIndex = cms.InputTag('truthLogicalGraphHitIndexProducer'),
    targets = cms.InputTag('truthBranchTargets', 'truthToRecoTargetsCaloBoundary'),
    name = cms.string('TruthCB'),
    doc = cms.string('MC-truth graph particles at the calo boundary'),
    skipNonExistingSrc = cms.bool(True),
    requireHGCALHits = cms.bool(True),
    precision = cms.int32(-1),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
