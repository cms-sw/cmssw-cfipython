import FWCore.ParameterSet.Config as cms

def IRPCDigiProducer(*args, **kwargs):
  mod = cms.EDProducer('IRPCDigiProducer',
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
