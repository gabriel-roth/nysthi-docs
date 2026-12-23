# NYSTHI documentation

An unofficial guide to the [NYSTHI](https://github.com/nysthi/nysthi) plugin for VCV Rack. It isn't written or endorsed by NYSTHI, whose plugin and panel designs belong to their author. It covers version 2.4.23, tested on a Mac with Apple silicon, and other versions may behave differently.

<!-- list -->
All 149 of its modules have a page here. They're also listed [by tag](TAGS.md), using the VCV Library's tags.

- **TZ modules:** [TZOP](modules/TZOP.md), [TZEN Envelope](modules/TZEN.md), [TZMX FM Operators mixers](modules/TZMX.md), [TZVU VU-meter](modules/TZVU.md)
- **µ modules:** [µOPERATOR](modules/OP.md), [µENVELOPE](modules/EN.md), [µMIXER](modules/M1.md), [µMIXER2](modules/M2.md), [µSEQUENCER1](modules/SQ1.md), [µSEQUENCER2](modules/SQ2.md), [µSLEW](modules/SL.md), [µDELAY](modules/DL.md)
- **Buchla-style modules**
    - Buchla 208: [208 5 steps sequencer](modules/b208_5steps.md), [208 pulser](modules/b208_pulser.md), [208 envelope](modules/b208_envelope.md), [208 random + inverter](modules/b208_random.md), [208 LPG](modules/b208_dualLPG.md), [Polyphonic LPG](modules/PolyLPG.md)
    - Buchla 266: [SoyModelSOU](modules/SoyModelSOU.md), [SOUUtils](modules/SOU-UTILS.md)
    - Others: [Model277 Buchla 277 imitation](modules/Model277.md), [QuadPanner](modules/QuadPanner.md)
- **Serge and CGS-style modules:** [Programmer](modules/Programmer.md), [Nudger](modules/Nudger.md), [CV Spread](modules/CVSpread.md), [Dual Processor](modules/DualProcessor.md), [Infinite Melody](modules/InfiniteMelody.md), [Modulo Magic](modules/ModuloMagic.md), [Slope Detector](modules/SlopeDetector.md)
- **Scene modules:** [Janneker](modules/Janneker.md), [JannekerTimed](modules/JannekerTimed.md), [Jooper 8 channel](modules/Jooper.md), [Pepper](modules/Pepper.md), [4Hands](modules/4Hands.md)
- **BZ modules:** [BZ-MAPPER](modules/BZ-MAPPER.md), [BZ-XPAND](modules/BZ-XPAND.md), [BZ-XPANDXPAND](modules/BZ-XPANDXPAND.md), [BZ-ENVELOPE](modules/BZENVELOPE.md)
- **Oscillators and voices**
    - SevenSeas: [PolySevenSeas2](modules/PolySevenSeas2.md), [PolySevenSeas](modules/PolySevenSeas.md), [SevenSeas](modules/SevenSeas.md)
    - Others: [DeepNote](modules/DeepNote.md), [Phasor](modules/Phasor.md), [SAM](modules/SAM.md)
- **Samplers**
    - Simpler: [complexSimpler Sampler](modules/complexSimpler.md), [slimSimpler Sample Player](modules/slimSimpler.md), [SimplerFileControlExpander](modules/SimplerFileControlExpander.md), [QuadSimpler](modules/QuadSimpler.md), [QuadSimplerSlicerQuantizer](modules/QuadSimplerSlicerQuantizer.md)
    - Simpliciter: [Simpliciter](modules/Simpliciter.md), [Simpliciter Multi](modules/Simpliciter2.md), [confusingSimpler](modules/confusingSimpler.md), [SimplerTapeControl](modules/SimplerTapeControl.md)
    - Multisample players: [MusicalBox](modules/MusicalBox.md), [MusicalBox2](modules/MusicalBox2.md), [Sussudio](modules/Sussudio.md)
- **Recorders and loggers**
    - Recorders: [Stereo Recorder vers 2](modules/MasterRecorder2.md), [Polyphonic Recorder](modules/PolyRecorder.md), [PolyRecorder64 64 tracks](modules/PolyRecorder64.md)
    - LOGAN20: [LOGAN20 logger](modules/LOGAN20.md), [02NAGOL UN-logger](modules/02NAGOL.md)
- **Envelopes**
    - AD: [AttackDecay AD](modules/AttackDecay.md), [PolyAttackDecay Polyphonic AD](modules/PolyAttackDecay.md), [8 AD](modules/8AttackDecay.md)
    - ASR: [AttackSustainRelease4](modules/AttackSustainRelease4.md), [AttackSustainRelease8](modules/AttackSustainRelease8.md), [AttackSustainRelease16](modules/AttackSustainRelease16.md)
    - DAHD: [DelayAttackHoldDecay DAHD](modules/DelayAttackHoldDecay.md), [PolyDelayAttackHoldDecay PolyDAHD](modules/PolyDelayAttackHoldDecay.md)
    - Others: [PolyAttackDecaySustainRelease PolyADSR](modules/PolyAttackDecaySustainRelease.md), [DX7Envelope](modules/DX7Envelope.md), [EnvelopeFollower Envelope Follower](modules/NYEnvFollower.md)
- **LFOs, clocks, and timing**
    - LFOMultiPhase: [LFOMultiPhase](modules/LFOMultiPhase.md), [LFOMultiPhase2](modules/LFOMultiPhase2.md)
    - Trigger delays: [ELSKER](modules/MultiTriggerDelayer.md), [RAEL](modules/RAEL.md)
    - Timers: [ExpiredTime](modules/ExpiredTime.md), [TIMEX](modules/TIMEX.md)
    - Others: [ClockMultiplier](modules/ClockMultiplier.md), [Ratchet](modules/Ratchet.md), [Strummer](modules/Strummer.md)
- **Sequencers and controllers:** [SQUONK sequencer](modules/SQUONK.md), [TheCage](modules/TheCage.md), [BIGBUTTON](modules/BIGBUTTON.md), [Surveillance](modules/Surveillance.md)
- **Random and noise:** [Bitshifter BOH!NGLER](modules/Bitshifter.md), [metaAARDVARK](modules/metaAARDVARK.md)
- **Switches, logic, and gates**
    - Probability switches: [Bivio](modules/Bivio.md), [Bridges](modules/Bridges.md)
    - Others: [Flipper](modules/Flipper.md), [GateTrigMerger](modules/GateTrigMerger.md), [Logic AND, OR, XOR, NOT](modules/Logic.md)
- **CV utilities**
    - Fixed voltage sources: [FixedVoltageSource](modules/FixedVoltageSource.md), [SlimFixedVoltageSource](modules/SlimFixedVoltageSource.md), [SlimDualFixedVoltageSource](modules/SlimDualFixedVoltageSource.md)
    - Others: [ConstAddMult](modules/ConstAddMult.md), [Interleaver](modules/Interleaver.md), [Scale and Offset](modules/ScaleOffset.md)
- **Quantizers and tuning**
    - Quantizers: [EqualDivisionQuantizer](modules/EqualDivisionQuantizer.md), [ScalaQuantizer](modules/ScalaQuantizer.md), [MicrotonalHostHelper](modules/MicrotonalHostHelper.md)
    - Tuners: [HotTuna TUNER](modules/HotTuna.md), [GranTunismo](modules/GranTunismo.md), [Pitch2Voltage](modules/PitchVoltager.md), [TUNATHOR](modules/TUNATHOR.md)
- **Mixers and panning**
    - Mix: [mix4](modules/mix4.md), [mix8](modules/mix8.md), [mix16](modules/mix16.md)
    - Others: [AutoFader](modules/AutoFader.md), [VectorMixer](modules/VectorMixer.md)
- **Filters and dynamics:** [Quad DC Block](modules/4DCBlock.md), [Dica33 303 filter](modules/Dica33.md), [DYNAMO](modules/DYNAMO.md)
- **Chorus, phasers, and pitch**
    - Chorus: [Stereo Chorus and Tremolo](modules/StereoChorus2.md), [StereoChorus Chorus](modules/NYStereoChorus.md)
    - Phasers: [StereoPhaser Phaser](modules/NYStereoPhaser.md), [StereoPhaser2 phaser](modules/StereoPhaser2.md)
    - Others: [DOPPLAB Doppler simulator](modules/DOPPLAB.md), [STKPitchShifter](modules/STKPitchShifter.md)
- **Distortion:** [MagisterFuzz](modules/MagisterFuzz.md), [RodentV2](modules/RodentV2.md), [SmashMaster](modules/SmashMaster.md), [RXG100ChanA](modules/RXG100ChanA.md), [RXG100ChanB](modules/RXG100ChanB.md)
- **Delays**
    - Disc echoes: [JIRAJIRAECHO](modules/JIRAJIRAECHO.md), [NYECHOEcoeco](modules/NYECHOEcoeco.md)
    - Others: [ClockableDelay](modules/ClockableDelay.md), [DualFeedbackEcho](modules/DualFeedbackEcho.md), [DualSignalDelayer Dual Signal Delay](modules/DualSignalDelayer.md), [XattoDelayer](modules/XattoTime.md), [WORMHOLIZER](modules/WORMHOLIZER.md)
- **Reverbs**
    - Plate reverbs: [PlateVerb: Plate Reverb](modules/PlateVerb.md), [DissonantVerb: Plate Reverb](modules/DissonantVerb.md)
    - Others: [Ambuance Reverb](modules/Ambuance.md), [CONVOLVZILLA reverb](modules/CONVOLVZILLA.md)
- **Meters and displays**
    - VU meters: [Dual VU Meter with VCA](modules/VUMeterDual.md), [Single VU Meter](modules/VUMeterSingle.md), [Single Slim VU Meter](modules/VUMeterSlim.md), [PolyVoltageMeter](modules/PolyVoltageMeter.md)
    - Voltage meters: [GraphicMeter](modules/GraphicMeter.md), [MultiVoltimetro](modules/MultiVoltimetro.md)
    - Spectrum displays: [Spectre](modules/Spectre.md), [UNNYSTHIPLEASURESGRAPHER](modules/UNNYSTHIPLEASURESGRAPHER.md)
    - Others: [BIGNUMBER](modules/BIGNUMBER.md), [ETCHASKETCHOSCOPE](modules/XYdisplay.md), [YYdisplay](modules/YYdisplay.md)
- **Labels and blanks**
    - Labels: [Label](modules/Label.md), [LabelSlim](modules/LabelSlim.md)
    - Others: [NYSTHIOMETER](modules/NYSTHIOMETER.md)
<!-- /list -->

## Where the information comes from

Behavior was measured by running the real plugin outside Rack, one sample at a time. Where measuring wasn't practical, it was read from the compiled code. Nearly all of the tests were then repeated inside Rack 2.6.6 and gave the same results.

Every module was also opened, saved, reopened, and initialized in Rack. Displays, text fields, menus, file drops, keyboard shortcuts, and the documented crashes were tried there too.

Not yet tried in Rack itself:

- **Exact readings on XYdisplay and the VU meters.** They respond to signals in Rack, but the figures on their pages were only measured outside it.
- **Spectre's display.** The module opens and runs, but its picture was only checked outside Rack.
- **Menu items that open a file dialog.**

How closely the modules match the hardware they're based on hasn't been checked.

## Trigger inputs

A 10 V trigger that returns to 0 V works on every trigger input. With other signals, the inputs differ, sometimes within one module:

- **Some fire on any voltage above 0 V**, so noise or a small offset can set them off: 02NAGOL's START and STOP-CONTINUE, the Buchla 208 modules, BIGNUMBER, Bitshifter's USE RND and XOR, ClockableDelay, complexSimpler and slimSimpler, DX7Envelope, µENVELOPE, Jooper's GLOBAL and scene inputs, Pepper's NEXT and PREV, PolyAttackDecay, PolyAttackDecaySustainRelease, PolyDelayAttackHoldDecay, SAM's RANDOM, SQUONK's stage inputs, STKPitchShifter, Strummer's GLOBAL, UP, and DOWN, and TZEN.
- **Most must return to 0 V or below before they fire again.** A clock or gate that rests slightly above 0 V fires them only once.
- **A few need slightly more than 1 V:** ClockMultiplier, ELSKER, ExpiredTime, RAEL, and the solo and mute inputs of mix4, mix8, and mix16.
- **Some gate inputs need nearly 10 V:** Bridges, FixedVoltageSource, and GateTrigMerger. Infinite Melody's need more than 5 V.
