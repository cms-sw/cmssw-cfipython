import FWCore.ParameterSet.Config as cms

def edmtest_pool_TransitionValueChecker(*args, **kwargs):
  mod = cms.OutputModule('edmtest::pool::TransitionValueChecker',
    outputCommands = cms.untracked.vstring('keep *'),
    SelectEvents = cms.untracked.PSet(
      SelectEvents = cms.optional.vstring
    ),
    src = cms.required.InputTag,
    parent = cms.required.InputTag,
    special = cms.required.InputTag,
    specialParent = cms.required.InputTag
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
