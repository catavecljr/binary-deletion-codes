# PR 15 独立验收

2026-12-06。验收到 [82ab2a7](https://github.com/catavecljr/binary-deletion-codes/commit/82ab2a7f57b427e6df23eb02c98f7234eac2ec04)，批准并合入 [d3e669c](https://github.com/catavecljr/binary-deletion-codes/commit/d3e669c7687e4aef4c1764ffbef82d780afbb5a1)。[PR 正式评审](https://github.com/catavecljr/binary-deletion-codes/pull/15#pullrequestreview-6209560784)。

| 主张 | 复核结果 |
| --- | --- |
| $m=3$ 任意 $k\ge4$ | 接受充分范围 $q\ge5\binom{k}{3}+3k$。短角色流可以三等分得到可行分数解并积分化，校验了小 $k$ 的最大补度。余数脚本复跑 5,044 个 $(k,q)$。 |
| $N_{3,4}(19)=36$，最早统一起点 20 | 从最终提交的七份板工件重新生成共享 $R_{23}$ 和 $R_{01}$ 的弱面请求。用本地 MSVC 重编后，双 1133 单面 40/1944，跨面 0/5688，混合单面 0/864，跨面 0/1152。原九字母方格及删去一次 0 的方格均通过真实词校准。单个 1133 的两个角也分别复跑，无通过状态。单面、跨面和真实词条件分别保留。 |
| $m=4$ 的不等长净超额 | 接受 $E_4(k)=16\binom{k}{3}$、$k\ge3$，以及 $A_6(22,4)=8$。对指定字母的逆向实现中，同排或同列的串在两词中相对次序相反，跨串匹配只能沿行列同时增大的方向连接。后继串的秩上界由弱单调和严格对角步支持。两词辅助字母互斥，所以同时实现三个矩阵成立。七组极小词与 5,618 张合法词对矩阵复跑通过。全型极小值的完整穷举以托管运行作证。 |
| $m=2$ 临界右侧 | 76 行模板本地完成全部 2,850 对 LCS 检查，其中 684 对同部无共有字母。复核上抛区间的精确预算和两层导数反序，接受新下界。$q/\binom{k}{3}\to2$ 时下极限至少 $89337/27436$，上极限仍至多 $7/2$。 |

本机核对最终头 1,149 个改动文件。前后两个受检头的 20 份 ZIP、260 项数字退出码和 578 个成员均经对照。独立复跑记录见本目录 `collaboration/evidence/`。Windows 复跑在隔离的工作目录将 GNU 的位操作换为 C++20 的 `std::popcount` 和 `std::countl_zero`，数学搜索条件保持一致。[证明提交托管运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47628592044) · [最终提交托管运行](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47629025644)。

下一轮由 StellarMind-sci 主导选题、计划和实现，独立复核从届时提交的具体主张与证据入手。一般 $m$ 的下界、四重数全部等长阈值和临界右侧极限仍在研究中。

