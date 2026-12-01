package dev.sakurabloom.adventure.shrine;

import net.minecraft.client.model.HierarchicalModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.util.Mth;

final class YokaiModel extends HierarchicalModel<Yokai> {
    private final ModelPart root,body,head,earL,earR,frontL,frontR,rearL,rearR;
    private final ModelPart[] tails;

    YokaiModel(ModelPart root) {
        this.root=root;
        body=root.getChild("body");
        head=body.getChild("head");
        earL=head.getChild("earL");
        earR=head.getChild("earR");
        frontL=body.getChild("frontL");
        frontR=body.getChild("frontR");
        rearL=body.getChild("rearL");
        rearR=body.getChild("rearR");
        tails=new ModelPart[body.hasChild("tail2") ? 3 : body.hasChild("tail0") ? 1 : 0];
        for (int i=0;i<tails.length;i++) tails[i]=body.getChild("tail"+i);
    }

    @Override public ModelPart root() { return root; }

    @Override public void setupAnim(Yokai entity,float walk,float stride,float age,float yaw,float pitch) {
        root.getAllParts().forEach(ModelPart::resetPose);
        head.yRot += Mth.clamp(yaw,-60,60)*Mth.DEG_TO_RAD;
        head.xRot += pitch*Mth.DEG_TO_RAD;
        earL.zRot += .045F*Mth.sin(age*.12F);
        earR.zRot -= .05F*Mth.sin(age*.13F+.8F);
        float swing=Mth.cos(walk*.72F)*stride;
        if (tails.length==0) {
            float hop=Math.abs(swing);
            body.y -= hop*1.35F;
            body.xRot -= swing*.13F;
            rearL.xRot += swing*.75F; rearR.xRot += swing*.75F;
            frontL.xRot -= swing*.60F; frontR.xRot -= swing*.60F;
            earL.xRot -= hop*.17F; earR.xRot -= hop*.21F;
        } else {
            frontL.xRot+=swing; rearR.xRot+=swing;
            rearL.xRot-=swing; frontR.xRot-=swing;
            for (int i=0;i<tails.length;i++) {
                tails[i].yRot += Mth.sin(age*.10F+i*.77F)*.13F;
                tails[i].xRot += Mth.sin(age*.075F+i)*.055F+Math.abs(swing)*.10F;
            }
        }
    }
}
