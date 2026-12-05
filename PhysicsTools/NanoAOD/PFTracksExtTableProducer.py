import FWCore.ParameterSet.Config as cms

def PFTracksExtTableProducer(*args, **kwargs):
  mod = cms.EDProducer('PFTracksExtTableProducer',
    src = cms.InputTag('pfTracks'),
    name = cms.string('Track'),
    propagation = cms.PSet(
      useSimpleGeometry = cms.bool(True),
      useStation2 = cms.bool(True),
      fallbackToME1 = cms.bool(False),
      cosmicPropagationHypothesis = cms.bool(False),
      useMB2InOverlap = cms.bool(False),
      useTrack = cms.string('tracker'),
      useState = cms.string('atVertex'),
      propagatorAlong = cms.ESInputTag('', 'hltESPSteppingHelixPropagatorAlong'),
      propagatorAny = cms.ESInputTag('', 'SteppingHelixPropagatorAny'),
      propagatorOpposite = cms.ESInputTag('', 'hltESPSteppingHelixPropagatorOpposite')
    ),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
