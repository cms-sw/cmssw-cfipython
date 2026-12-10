import FWCore.ParameterSet.Config as cms

def ElinkOccupancyHarvester(*args, **kwargs):
  mod = cms.EDProducer('ElinkOccupancyHarvester',
    TopFolder = cms.string('InnerTrackerV/ELink'),
    OccupancyMapName = cms.string('eLinkOccupancyMap'),
    savePlots = cms.untracked.bool(False),
    plotDir = cms.untracked.string('.'),
    plotFormats = cms.untracked.vstring(
      'png',
      'pdf'
    ),
    plotZMax = cms.untracked.double(1.6),
    referenceFile = cms.untracked.string(''),
    deltaBins = cms.untracked.int32(80),
    deltaMin = cms.untracked.double(-0.45),
    deltaMax = cms.untracked.double(0.15),
    occupancyAvg = cms.PSet(
      name = cms.string('eLinkOccupancyAvg'),
      title = cms.string('Event-averaged ELink occupancy;occupancy;ELinks'),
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
