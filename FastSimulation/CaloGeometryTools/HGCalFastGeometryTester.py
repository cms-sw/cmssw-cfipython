import FWCore.ParameterSet.Config as cms

def HGCalFastGeometryTester(*args, **kwargs):
  mod = cms.EDAnalyzer('HGCalFastGeometryTester',
    nameSense = cms.string('HGCalEESensitive'),
    benchmark = cms.bool(True),
    maxCells = cms.int32(-1),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
