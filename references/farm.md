# Render on many machines

Final frames are the expensive part of a film. This chapter keeps the bill small and the night calm. The numbers come from the hummingbird film: 480 frames in 4K on up to eight rented cards.

## Before the final render

1. **Agree on three things with the user:** a spending limit, the hour the film has to be ready, and the hour by which a reviewed draft must have passed.
2. **Review a cheap draft of the whole film.** Render every frame small, at half the delivery width or less (for this 4K film, 960 pixels wide and 48 samples were enough), run the checks from [comparing](comparing.md) over all frames, and give the draft, the brief and the reference pictures to reviewers who have not seen the work. Fix what they find before a single final frame is rendered. In the hummingbird film the review began half an hour after the final render had started, and most of the 4K frames from almost an hour on several cards had to be set aside.
3. **Search the frame for cut ends and corners.** By script, for everything that enters the picture: does a stem, branch or tube end inside the frame, and are the straight pieces of an outline longer than a few pixels at its closest distance? This fault came back in almost every review.
4. **Time about eight frames spread over all shots,** on one card of the kind that will render the film. If it has to be rented, get the user's yes to its price first, and rent only this one until step 7 is done. One typical frame misleads. Finished frames took between one and ten minutes each.
5. **Find the one thing that makes the slowest frame slow.** At a fixed low sample count, switch off motion blur, light bounces, layers and single objects in turn. Thousands of copies that each move while the shutter is open are a likely cause. Fusing 20,519 separate feathers into one moving surface took a frame from 194 to 26 seconds with the same look.
6. **Choose samples by looking.** Render finished frames with half and with double the samples and compare them at full size. If they match, take the lower number. Set it per shot.
7. **Work out the cost.** For every shot: frames × seconds per frame ÷ 3600 × price per hour. Add setup, building the scene on each machine, tests and storage. Plan the final render at no more than half of the limit: in the hummingbird film one clean pass over all frames was less than half of the whole bill, and tests and corrected rounds were the rest. If it does not fit, cure the slowest shot first, then lower the samples, then the resolution. Ask before changing the length or the frame rate. Stop starting frames when the money left only covers copying the files home.

Time a few frames on the user's own computer as well. Render finals there only if the measured total fits the deadline and the user agrees to have the computer busy that long. Otherwise rent. If renting is ruled out, the limit is hours instead of money: the frames have to fit into about half of the hours left, and what does not fit is cut in the order of step 7. Check free disk space, and do not let packing and rendering compete for the same processors.

## Choose and test the machines

- Ask in the first hour which provider the user has an account with. The user signs in and adds credit. Name the price per hour and get a yes before starting a machine.
- Install the same Blender version everywhere, and confirm with one frame that Cycles really uses the card.
- Read the account's limit on cards. Time the same frame on each kind of card on offer and compare cost per frame, not speed. A card that took a fifth longer at two thirds of the price was the better buy, and it was still available when the fast one was sold out.
- Measure the lines between the machines and to the user's computer. Take as collecting machine the one that all others can reach and that sends home fastest. With some providers, machines in the same data center cannot reach each other at their public address.
- If an upload is slow, send large files in pieces over several connections to a well-connected machine and copy from there. One upload went from 0.2 to 6 MB per second that way. Or let each machine build the scene itself and compare fingerprints.
- Give every machine a key of its own. Never copy the user's keys to a rented machine.
- **Prove that separate starts give the same picture.** Render two or three busy frames in several freshly started processes and on two machines and compare them in numbers. Only noise may differ. Repeat this after every change of lamps or light linking.
- Keep one card as a test bench. Tests on a card that is rendering distort the times and slow the film.

## Share the frames

- All cards take frames from one list. A frame counts when it has been opened and checked, not when the file exists. Keep one connection open for claiming work: opening a new one each time cost up to 16 seconds per frame.
- Start with every sixteenth frame, then every eighth, and so on. The whole film can be judged early, and an unfinished render still covers everything. As soon as those stills pass, move two or three runs of neighboring frames forward, because flicker shows only there.
- Keep samples and noise limits per shot in a small file that every machine reads before each frame. Quality and finish time can then be adjusted while the farm runs.
- Lay every finished frame on one sheet and look at it while the rest renders.
- When a fault turns up, list the frames it touches and reserve them so that no card starts them. Let the rest continue. Write down which version of the scene each range comes from.
- Save final frames as linear EXR with depth or mist. Haze, sunbeams and grading can then be corrected in the finishing step. The hummingbird frames were saved only as finished pictures. When its mist proved too thin, a separate pass had to measure it for 197 frames.

## Watch it and rehearse the end

- Show for each card the frame it works on, for how long, and how much of the program's memory is on the card. Compare that with the expected time for that shot before calling it stuck. A program that started while the card was full stays slow, so restart it.
- Near the end, list the frames that are neither done nor claimed and give them to idle cards.
- While frames render, run finishing, sound, packing, copying and checking once with borrowed frames on the machine that will do it. Play the result in the user's own player and compare its colors with the frames. Let the joining start before the last frames are in.
- Give each late improvement a deadline and a fallback: the hour of the decision, the extra card hours, the new finish time, and the complete version that ships if the result is not clearly better. Score each finding by how bad and how visible it is. Leave small ones on a list for the report.

## End it cleanly

- Give every machine an automatic stop time when it starts. Keep a list of the machines you rented, and stop or remove only those, by id.
- Copy each finished file home with its checksum as soon as it exists. The session or a machine can end at any moment. A stopped machine may not get its card back, and its disk still costs money.
- Remove helpers once their work is confirmed on the collecting machine. Remove the collecting machine once the files are home with matching checksums.
- Report the estimated and the real cost.
