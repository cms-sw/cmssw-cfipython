import FWCore.ParameterSet.Config as cms

def edmtest_rntuple_temp_FileBlockNotificationTestOutputModule(*args, **kwargs):
  mod = cms.OutputModule('edmtest::rntuple_temp::FileBlockNotificationTestOutputModule',
    outputCommands = cms.untracked.vstring('keep *'),
    SelectEvents = cms.untracked.PSet(
      SelectEvents = cms.optional.vstring
    ),
    nullReaders = cms.required.untracked.bool,
    expectedFileBlockKind = cms.untracked.string('any'),
    expectedProcesses = cms.required.untracked.vstring,
    expectedFiles = cms.required.untracked.uint32
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
