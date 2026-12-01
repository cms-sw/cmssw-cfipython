import FWCore.ParameterSet.Config as cms

def TestHGCalSoARecHitsSource(*args, **kwargs):
  mod = cms.EDProducer('TestHGCalSoARecHitsSource',
    events = cms.VPSet(
      template = cms.PSetTemplate(
        dim1 = cms.vdouble(),
        dim2 = cms.vdouble(),
        dim3 = cms.vdouble(),
        energy = cms.vdouble(),
        sigmaNoise = cms.vdouble(),
        time = cms.vdouble(),
        timeError = cms.vdouble(),
        layer = cms.vint32(),
        detid = cms.vuint32()
      )
    ),
    layerSizesExcess = cms.uint32(0),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
