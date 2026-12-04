package dev.sakurabloom.adventure.shrine;

import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;

final class MaidenModel extends PlayerModel<ShrineMaiden> {
    MaidenModel(ModelPart root) {
        super(root, true);
    }

    @Override
    public void setupAnim(ShrineMaiden maiden, float step, float stride, float age, float yaw, float pitch) {
        float prayer = maiden.prayerPose(age - maiden.tickCount);
        super.setupAnim(maiden, step, stride, age, yaw * (1F - prayer), Mth.lerp(prayer, pitch, 18F));
        if (prayer > 0F) {
            foldArm(leftArm, 1F, prayer);
            foldArm(rightArm, -1F, prayer);
            leftSleeve.copyFrom(leftArm);
            rightSleeve.copyFrom(rightArm);
        }
    }

    private static void foldArm(ModelPart arm, float side, float prayer) {
        arm.xRot = Mth.lerp(prayer, arm.xRot, -1.15F);
        arm.yRot = Mth.lerp(prayer, arm.yRot, side * .47F);
        arm.zRot = Mth.lerp(prayer, arm.zRot, side * .08F);
    }
}
