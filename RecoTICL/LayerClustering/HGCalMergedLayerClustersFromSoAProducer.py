import FWCore.ParameterSet.Config as cms

def HGCalMergedLayerClustersFromSoAProducer(*args, **kwargs):
  mod = cms.EDProducer('HGCalMergedLayerClustersFromSoAProducer',
    layerClustersSoA = cms.VInputTag(
      'hgcalSoALayerClustersEE',
      'hgcalSoALayerClustersHSi',
      'hgcalSoALayerClustersHSci'
    ),
    hgcalRecHitsSoA = cms.VInputTag(
      'hgcalSoARecHitsEE',
      'hgcalSoARecHitsHSi',
      'hgcalSoARecHitsHSci'
    ),
    hgcalRecHitsLayerClustersSoA = cms.VInputTag(
      'hgcalCLUEsteringEE',
      'hgcalCLUEsteringHSi',
      'hgcalCLUEsteringHSci'
    ),
    extraLayerClusters = cms.VInputTag(),
    extraTimeLayerClusters = cms.VInputTag(),
    timeClname = cms.string('timeLayerCluster'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
