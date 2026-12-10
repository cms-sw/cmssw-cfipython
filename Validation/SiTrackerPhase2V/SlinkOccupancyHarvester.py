import FWCore.ParameterSet.Config as cms

def SlinkOccupancyHarvester(*args, **kwargs):
  mod = cms.EDProducer('SlinkOccupancyHarvester',
    TopFolder = cms.string('InnerTrackerV/SLink'),
    OccupancyMapName = cms.string('slinkOccupancyMap'),
    savePlots = cms.untracked.bool(False),
    plotDir = cms.untracked.string('.'),
    plotFormats = cms.untracked.vstring(
      'png',
      'pdf'
    ),
    plotZMax = cms.untracked.double(1.6),
    occupancyAvg = cms.PSet(
      name = cms.string('slinkOccupancyAvg'),
      title = cms.string('Event-averaged SLink occupancy;occupancy;SLinks'),
      NxBins = cms.int32(33),
      xmax = cms.double(1.6),
      xmin = cms.double(0),
      switch = cms.bool(True)
    ),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
