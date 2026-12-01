import FWCore.ParameterSet.Config as cms

def TestHGCalLayerClustersChecker(*args, **kwargs):
  mod = cms.EDAnalyzer('TestHGCalLayerClustersChecker',
    components = cms.VPSet(
      template = cms.PSetTemplate(
        recHits = cms.required.InputTag,
        clustering = cms.required.InputTag,
        layerClusters = cms.required.InputTag,
        algoId = cms.required.int32,
        isScintillator = cms.bool(False),
        expectedNumberOfClusters = cms.vint32()
      )
    ),
    mergedLayerClusters = cms.required.InputTag,
    extraLayerClusters = cms.required.InputTag,
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
