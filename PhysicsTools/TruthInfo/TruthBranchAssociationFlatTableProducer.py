import FWCore.ParameterSet.Config as cms

def TruthBranchAssociationFlatTableProducer(*args, **kwargs):
  mod = cms.EDProducer('TruthBranchAssociationFlatTableProducer',
    src = cms.InputTag('truthBranchTracksterAssociators', 'ticlTrackstersCLUE3DHighRecoToTruthFixed'),
    targets = cms.InputTag('ticlTruthCBTable', 'selected'),
    direction = cms.string('recoToTruth'),
    name = cms.string('CLUE3DHighToTruthCB'),
    doc = cms.string('ticlTrackstersCLUE3DHigh -> calo-boundary truth association'),
    skipNonExistingSrc = cms.bool(True),
    precision = cms.int32(-1),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
