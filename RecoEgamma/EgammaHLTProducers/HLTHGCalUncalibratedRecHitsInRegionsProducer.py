import FWCore.ParameterSet.Config as cms

def HLTHGCalUncalibratedRecHitsInRegionsProducer(*args, **kwargs):
  mod = cms.EDProducer('HLTHGCalUncalibratedRecHitsInRegionsProducer',
    outputProductNames = cms.vstring('EcalRegionalRecHitsEB'),
    inputCollTags = cms.VInputTag('hltHcalDigis'),
    etaPhiRegions = cms.VPSet(
      cms.PSet(
        inputColl = cms.InputTag('hltEgammaCandidates'),
        maxDEta = cms.double(0),
        maxDPhi = cms.double(0),
        maxDeltaR = cms.double(0.5),
        maxEt = cms.double(-1),
        minEt = cms.double(-1),
        type = cms.string('RecoEcalCandidate')
      ),
      template = cms.PSetTemplate(
        type = cms.required.string,
        minEt = cms.required.double,
        maxEt = cms.required.double,
        maxDeltaR = cms.required.double,
        maxDEta = cms.required.double,
        maxDPhi = cms.required.double,
        inputColl = cms.required.InputTag
      )
    ),
    ticlGeom = cms.ESInputTag('', ''),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
