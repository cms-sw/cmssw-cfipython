import FWCore.ParameterSet.Config as cms

def HGCalLayerClustersFromSoAProducer(*args, **kwargs):
  mod = cms.EDProducer('HGCalLayerClustersFromSoAProducer',
    src = cms.InputTag('hltHgcalSoALayerClustersProducer'),
    hgcalRecHitsLayerClustersSoA = cms.InputTag('hltHgcalSoARecHitsLayerClustersProducer'),
    hgcalRecHitsSoA = cms.InputTag('hltHgcalSoARecHitsProducer'),
    timeClname = cms.string('timeLayerCluster'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
