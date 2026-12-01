package dev.sakurabloom.adventure.shrine;

import dev.sakurabloom.SakuraBloom;
import dev.sakurabloom.adventure.client.BoxGeometry;
import net.minecraft.client.model.HierarchicalModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;

import java.util.HashMap;
import java.util.Map;

/** Bakes the same Bedrock texture nets and moving bones used by the player model. */
final class MaidenModel extends HierarchicalModel<ShrineMaiden> {
    static final ResourceLocation SKIN = SakuraBloom.id("ysm/shrine_maiden/textures/keeper.png");
    private final ModelPart root;
    private final Map<String, ModelPart> bones = new HashMap<>();

    MaidenModel(ModelPart root) {
        this.root = root;
        for (String name : new String[]{"Body","Head","LeftArm","RightArm","LeftForeArm","RightForeArm",
            "LeftLeg","RightLeg","LeftHakama","RightHakama","LeftObiTail","RightObiTail","BackHair"}) {
            bones.put(name, getAnyDescendantWithName(name).orElseThrow());
        }
    }

    static LayerDefinition layer() {
        return BoxGeometry.bake(SakuraBloom.id("ysm/shrine_maiden/models/main.json"));
    }

    @Override public ModelPart root() { return root; }

    @Override public void setupAnim(ShrineMaiden maiden,float step,float stride,float age,float yaw,float pitch) {
        root.getAllParts().forEach(ModelPart::resetPose);
        var head = bones.get("Head");
        head.yRot = Mth.clamp(yaw,-65,65)*Mth.DEG_TO_RAD;
        head.xRot = pitch*Mth.DEG_TO_RAD;
        bones.get("BackHair").xRot += Mth.sin(age*.085F)*.025F;
        if (maiden.isShiftKeyDown()) {
            bones.get("Body").xRot = .10F;
            head.xRot += .23F;
        }
        poseSide("Left",1,maiden.isShiftKeyDown(),step,stride,age);
        poseSide("Right",-1,maiden.isShiftKeyDown(),step,stride,age);
    }

    private void poseSide(String side,int sign,boolean pray,float step,float stride,float age) {
        float walk = Mth.cos(step*.6662F)*stride*sign;
        bones.get(side+"Leg").xRot = walk*.90F;
        bones.get(side+"Hakama").xRot = walk*.58F;
        bones.get(side+"ObiTail").xRot += walk*.23F + Mth.sin(age*.08F)*.03F;
        var arm = bones.get(side+"Arm");
        var forearm = bones.get(side+"ForeArm");
        arm.xRot = pray ? -.78F : -walk*.68F;
        if (pray) {
            arm.zRot += sign*.19F;
            arm.yRot = -sign*.18F;
            forearm.xRot = -.65F;
            forearm.yRot = -sign*.41F;
            forearm.zRot = sign*.27F;
        } else {
            forearm.xRot = -.11F - Mth.abs(walk)*.13F;
            arm.zRot += Mth.sin(age*.07F)*sign*.026F;
        }
    }
}
