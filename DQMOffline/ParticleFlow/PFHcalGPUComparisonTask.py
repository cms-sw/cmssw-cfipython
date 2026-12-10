import FWCore.ParameterSet.Config as cms

def PFHcalGPUComparisonTask(*args, **kwargs):
  mod = cms.EDProducer('PFHcalGPUComparisonTask',
    compDir = cms.untracked.string('HLT/HeterogeneousComparisons/ParticleFlow/HCAL'),
    pfClusterToken_ref = cms.untracked.InputTag('hltParticleFlowClusterHCALSerialSync'),
    pfClusterToken_target = cms.untracked.InputTag('hltParticleFlowClusterHCAL'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
