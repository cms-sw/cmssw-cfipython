import FWCore.ParameterSet.Config as cms

def TICLCandidateProducer(*args, **kwargs):
  mod = cms.EDProducer('TICLCandidateProducer',
    ticlGeom = cms.ESInputTag('', ''),
    muonInterpretationDescPSet = cms.PSet(
      delta_tk_ts = cms.double(0.1),
      mip_energy_max = cms.double(10),
      onnx_model_path = cms.string(''),
      algo_verbosity = cms.int32(0),
      type = cms.string('Muon')
    
    ),
    pluginInferenceAlgoTracksterInferenceByPFN = cms.PSet(
      algo_verbosity = cms.int32(0),
      onnxPIDModelPath = cms.string(''),
      onnxEnergyModelPath = cms.string(''),
      inputNames = cms.vstring(
        'input',
        'input_tr_features'
      ),
      output_en = cms.vstring('enreg_output'),
      output_id = cms.vstring('pid_output'),
      eid_min_cluster_energy = cms.float(1),
      eid_n_layers = cms.int32(50),
      eid_n_clusters = cms.int32(10),
      doPID = cms.int32(1),
      doRegression = cms.int32(1),
      miniBatchSize = cms.untracked.int32(64),
      type = cms.string('TracksterInferenceByPFN')
    ),
    interpretationDescPSet = cms.PSet(
      delta_tk_ts_layer1 = cms.float(0.02),
      delta_tk_ts_interface = cms.float(0.03),
      timing_quality_threshold = cms.float(0.5),
      algo_verbosity = cms.int32(0),
      type = cms.string('General')
    
    ),
    egamma_tracksters_collections = cms.VInputTag('ticlTracksterLinks'),
    egamma_tracksterlinks_collections = cms.VInputTag('ticlTracksterLinks'),
    general_tracksters_collections = cms.VInputTag('ticlTracksterLinks'),
    general_tracksterlinks_collections = cms.VInputTag('ticlTracksterLinks'),
    original_masks = cms.VInputTag('hgcalMergeLayerClusters:InitialLayerClustersMask'),
    layer_clusters = cms.InputTag('hgcalMergeLayerClusters'),
    layer_clustersTime = cms.InputTag('hgcalMergeLayerClusters', 'timeLayerCluster'),
    tracks = cms.InputTag('generalTracks'),
    timingSoA = cms.InputTag('mtdSoA'),
    muons = cms.InputTag('muons1stStep'),
    detector = cms.string('HGCAL'),
    propagator = cms.string('PropagatorWithMaterial'),
    useMTDTiming = cms.bool(True),
    useTimingAverage = cms.bool(True),
    timingQualityThreshold = cms.float(0.5),
    cutTk = cms.string('1.48 < abs(eta) < 3.0 && pt > 1. && quality("highPurity") && hitPattern().numberOfLostHits("MISSING_OUTER_HITS") < 5'),
    regressionAndPid = cms.bool(True),
    inferenceAlgo = cms.string('TracksterInferenceByPFN'),
    mightGet = cms.optional.untracked.vstring
  )
  for a in args:
    mod.update_(a)
  mod.update_(kwargs)
  return mod
