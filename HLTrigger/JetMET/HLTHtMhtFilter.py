import FWCore.ParameterSet.Config as cms

def HLTHtMhtFilter(*args, **kwargs):
  mod = cms.EDFilter('HLTHtMhtFilter',
    saveTags = cms.bool(True),
    mhtLabels = cms.VInputTag('hltHtMhtProducer'),
    minMht = cms.vdouble(70),
    htLabels = cms.VInputTag(),
    minHt = cms.vdouble(),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
