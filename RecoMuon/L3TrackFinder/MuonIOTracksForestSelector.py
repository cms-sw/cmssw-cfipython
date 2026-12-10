import FWCore.ParameterSet.Config as cms

def MuonIOTracksForestSelector(*args, **kwargs):
  mod = cms.EDProducer('MuonIOTracksForestSelector',
    tracks = cms.InputTag('hltPhase2MuonPixelTracks'),
    l1TkMuons = cms.InputTag('l1tTkMuonsGmt'),
    l1TkMuonStubs = cms.InputTag('l1tStubsGmt', 'tps'),
    dtSegments = cms.InputTag('hltDt4DSegments'),
    cscSegments = cms.InputTag('hltCscSegments'),
    gemSegments = cms.InputTag('hltGemSegments'),
    gemRecHits = cms.InputTag('hltGemRecHits'),
    rpcRecHits = cms.InputTag('hltRpcRecHits'),
    model = cms.required.FileInPath,
    decisionThreshold = cms.double(0.5),
    ptBinEdges = cms.vdouble(),
    decisionThresholds = cms.vdouble(),
    nFeatures = cms.int32(46),
    dumpFeatures = cms.untracked.bool(False),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
