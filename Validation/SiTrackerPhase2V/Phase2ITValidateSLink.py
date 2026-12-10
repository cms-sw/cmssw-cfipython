import FWCore.ParameterSet.Config as cms

def Phase2ITValidateSLink(*args, **kwargs):
  mod = cms.EDProducer('Phase2ITValidateSLink',
    src = cms.InputTag('BitStreamToRawProducer'),
    trigger_rate = cms.untracked.double(750000),
    slink_bandwidth = cms.untracked.double(25000000000),
    dataSizeMax = cms.untracked.double(800),
    folder = cms.untracked.string('InnerTrackerV/SLink'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
