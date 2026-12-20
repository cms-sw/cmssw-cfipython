import FWCore.ParameterSet.Config as cms

def MemoryMappedFilesReport(*args, **kwargs):
  mod = cms.Service('MemoryMappedFilesReport',
    collectPaths = cms.untracked.bool(False),
    allModules = cms.untracked.bool(False)
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
