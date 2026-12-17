# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateClusterInstanceBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_type': 'str',
        'instance_num': 'int',
        'flavor': 'str',
        'volume_type': 'str',
        'volume_size': 'int',
        'flavor_type': 'str'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'instance_num': 'instance_num',
        'flavor': 'flavor',
        'volume_type': 'volume_type',
        'volume_size': 'volume_size',
        'flavor_type': 'flavor_type'
    }

    def __init__(self, instance_type=None, instance_num=None, flavor=None, volume_type=None, volume_size=None, flavor_type=None):
        r"""CreateClusterInstanceBody

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**：节点类型。 **约束限制**：必选，不允许空白；取值随引擎不同，需与集群引擎匹配。 **取值范围**：hbase 取 hmaster、regionserver； - doris 与 starrocks 均取 frontend、backend； - clickhouse 取 server； 元数据节点取 zookeeper。 **默认取值**：不涉及。
        :type instance_type: str
        :param instance_num: **参数解释**：节点数量。 **约束限制**：必选，至少 1 个；具体上下限由所选引擎与节点类型决定，取值来源为规格查询接口返回的 instance_num_range。 创建时按引擎校验：Doris 与 StarRocks 的 FE、BE 下限为 3，Doris 的 BE 上限为 100，ClickHouse 的 server 下限为 2， 各引擎的上限受账号配额限制，可通过规格查询接口获取。 不同引擎对副本数有奇偶要求，不满足时创建失败。 **取值范围**：1-100，实际取值受上述引擎约束。 **默认取值**：不涉及。
        :type instance_num: int
        :param flavor: **参数解释**：节点规格，例如 8U32G、16U64G。 **约束限制**：flavor_type 为 0（规格模式）时必填，需在所选引擎的规格清单内。 **取值范围**：形如 8U32G，由 CPU 核数加大写 U、内存大小加大写 G 组成，例如 8U32G、16U64G。 **默认取值**：不涉及。
        :type flavor: str
        :param volume_type: **参数解释**：磁盘类型。 **约束限制**：条件必选，按节点类型与规格判定： HBase 的 hmaster 不需要设置该字段； ClickHouse 的 server 节点必须设置，缺失时返回 ClickHouse.4252（volume type is empty）； 命中免费规格的节点必须设置且取值固定，Doris 免费 frontend 要求 instance_num&#x3D;3、volume_type&#x3D;HIGH、volume_size&#x3D;200， 不满足时返回 CloudTable.0255； 其余节点按该字段选择存储介质，取值与规格查询接口返回的 volume_type 一致。 **取值范围**：大写字母串，云盘取值 COMMON、HIGH、NORMALHIGH、ULTRAHIGH、EXTREMEHIGH。 **默认取值**：不涉及。
        :type volume_type: str
        :param volume_size: **参数解释**：单节点磁盘大小，单位 GB。 **约束限制**：必填，且必须为 100 的整数倍。 创建时按引擎与节点类型校验上下限：Doris 与 StarRocks 的 FE 为 200-2000， Doris 的 BE 与 StarRocks 的 BE 均为 400 至账号配额上限，ClickHouse 的 server 不小于 500 且不超过账号配额上限， ClickHouse 的 zookeeper 不超过 1000，HBase 的 regionserver 不超过 30000； 超出范围时创建失败。 **取值范围**：1-30000，实际取值受上述引擎与节点类型约束。 **默认取值**：不涉及。
        :type volume_size: int
        :param flavor_type: **参数解释**：节点计费规格模式。 **约束限制**：可选。0 表示按规格（flavor）创建，1 表示按计算单元（CU）模式创建。 **取值范围**：0、1。 **默认取值**：0。
        :type flavor_type: str
        """
        
        

        self._instance_type = None
        self._instance_num = None
        self._flavor = None
        self._volume_type = None
        self._volume_size = None
        self._flavor_type = None
        self.discriminator = None

        self.instance_type = instance_type
        self.instance_num = instance_num
        self.flavor = flavor
        if volume_type is not None:
            self.volume_type = volume_type
        self.volume_size = volume_size
        if flavor_type is not None:
            self.flavor_type = flavor_type

    @property
    def instance_type(self):
        r"""Gets the instance_type of this CreateClusterInstanceBody.

        **参数解释**：节点类型。 **约束限制**：必选，不允许空白；取值随引擎不同，需与集群引擎匹配。 **取值范围**：hbase 取 hmaster、regionserver； - doris 与 starrocks 均取 frontend、backend； - clickhouse 取 server； 元数据节点取 zookeeper。 **默认取值**：不涉及。

        :return: The instance_type of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this CreateClusterInstanceBody.

        **参数解释**：节点类型。 **约束限制**：必选，不允许空白；取值随引擎不同，需与集群引擎匹配。 **取值范围**：hbase 取 hmaster、regionserver； - doris 与 starrocks 均取 frontend、backend； - clickhouse 取 server； 元数据节点取 zookeeper。 **默认取值**：不涉及。

        :param instance_type: The instance_type of this CreateClusterInstanceBody.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def instance_num(self):
        r"""Gets the instance_num of this CreateClusterInstanceBody.

        **参数解释**：节点数量。 **约束限制**：必选，至少 1 个；具体上下限由所选引擎与节点类型决定，取值来源为规格查询接口返回的 instance_num_range。 创建时按引擎校验：Doris 与 StarRocks 的 FE、BE 下限为 3，Doris 的 BE 上限为 100，ClickHouse 的 server 下限为 2， 各引擎的上限受账号配额限制，可通过规格查询接口获取。 不同引擎对副本数有奇偶要求，不满足时创建失败。 **取值范围**：1-100，实际取值受上述引擎约束。 **默认取值**：不涉及。

        :return: The instance_num of this CreateClusterInstanceBody.
        :rtype: int
        """
        return self._instance_num

    @instance_num.setter
    def instance_num(self, instance_num):
        r"""Sets the instance_num of this CreateClusterInstanceBody.

        **参数解释**：节点数量。 **约束限制**：必选，至少 1 个；具体上下限由所选引擎与节点类型决定，取值来源为规格查询接口返回的 instance_num_range。 创建时按引擎校验：Doris 与 StarRocks 的 FE、BE 下限为 3，Doris 的 BE 上限为 100，ClickHouse 的 server 下限为 2， 各引擎的上限受账号配额限制，可通过规格查询接口获取。 不同引擎对副本数有奇偶要求，不满足时创建失败。 **取值范围**：1-100，实际取值受上述引擎约束。 **默认取值**：不涉及。

        :param instance_num: The instance_num of this CreateClusterInstanceBody.
        :type instance_num: int
        """
        self._instance_num = instance_num

    @property
    def flavor(self):
        r"""Gets the flavor of this CreateClusterInstanceBody.

        **参数解释**：节点规格，例如 8U32G、16U64G。 **约束限制**：flavor_type 为 0（规格模式）时必填，需在所选引擎的规格清单内。 **取值范围**：形如 8U32G，由 CPU 核数加大写 U、内存大小加大写 G 组成，例如 8U32G、16U64G。 **默认取值**：不涉及。

        :return: The flavor of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._flavor

    @flavor.setter
    def flavor(self, flavor):
        r"""Sets the flavor of this CreateClusterInstanceBody.

        **参数解释**：节点规格，例如 8U32G、16U64G。 **约束限制**：flavor_type 为 0（规格模式）时必填，需在所选引擎的规格清单内。 **取值范围**：形如 8U32G，由 CPU 核数加大写 U、内存大小加大写 G 组成，例如 8U32G、16U64G。 **默认取值**：不涉及。

        :param flavor: The flavor of this CreateClusterInstanceBody.
        :type flavor: str
        """
        self._flavor = flavor

    @property
    def volume_type(self):
        r"""Gets the volume_type of this CreateClusterInstanceBody.

        **参数解释**：磁盘类型。 **约束限制**：条件必选，按节点类型与规格判定： HBase 的 hmaster 不需要设置该字段； ClickHouse 的 server 节点必须设置，缺失时返回 ClickHouse.4252（volume type is empty）； 命中免费规格的节点必须设置且取值固定，Doris 免费 frontend 要求 instance_num=3、volume_type=HIGH、volume_size=200， 不满足时返回 CloudTable.0255； 其余节点按该字段选择存储介质，取值与规格查询接口返回的 volume_type 一致。 **取值范围**：大写字母串，云盘取值 COMMON、HIGH、NORMALHIGH、ULTRAHIGH、EXTREMEHIGH。 **默认取值**：不涉及。

        :return: The volume_type of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._volume_type

    @volume_type.setter
    def volume_type(self, volume_type):
        r"""Sets the volume_type of this CreateClusterInstanceBody.

        **参数解释**：磁盘类型。 **约束限制**：条件必选，按节点类型与规格判定： HBase 的 hmaster 不需要设置该字段； ClickHouse 的 server 节点必须设置，缺失时返回 ClickHouse.4252（volume type is empty）； 命中免费规格的节点必须设置且取值固定，Doris 免费 frontend 要求 instance_num=3、volume_type=HIGH、volume_size=200， 不满足时返回 CloudTable.0255； 其余节点按该字段选择存储介质，取值与规格查询接口返回的 volume_type 一致。 **取值范围**：大写字母串，云盘取值 COMMON、HIGH、NORMALHIGH、ULTRAHIGH、EXTREMEHIGH。 **默认取值**：不涉及。

        :param volume_type: The volume_type of this CreateClusterInstanceBody.
        :type volume_type: str
        """
        self._volume_type = volume_type

    @property
    def volume_size(self):
        r"""Gets the volume_size of this CreateClusterInstanceBody.

        **参数解释**：单节点磁盘大小，单位 GB。 **约束限制**：必填，且必须为 100 的整数倍。 创建时按引擎与节点类型校验上下限：Doris 与 StarRocks 的 FE 为 200-2000， Doris 的 BE 与 StarRocks 的 BE 均为 400 至账号配额上限，ClickHouse 的 server 不小于 500 且不超过账号配额上限， ClickHouse 的 zookeeper 不超过 1000，HBase 的 regionserver 不超过 30000； 超出范围时创建失败。 **取值范围**：1-30000，实际取值受上述引擎与节点类型约束。 **默认取值**：不涉及。

        :return: The volume_size of this CreateClusterInstanceBody.
        :rtype: int
        """
        return self._volume_size

    @volume_size.setter
    def volume_size(self, volume_size):
        r"""Sets the volume_size of this CreateClusterInstanceBody.

        **参数解释**：单节点磁盘大小，单位 GB。 **约束限制**：必填，且必须为 100 的整数倍。 创建时按引擎与节点类型校验上下限：Doris 与 StarRocks 的 FE 为 200-2000， Doris 的 BE 与 StarRocks 的 BE 均为 400 至账号配额上限，ClickHouse 的 server 不小于 500 且不超过账号配额上限， ClickHouse 的 zookeeper 不超过 1000，HBase 的 regionserver 不超过 30000； 超出范围时创建失败。 **取值范围**：1-30000，实际取值受上述引擎与节点类型约束。 **默认取值**：不涉及。

        :param volume_size: The volume_size of this CreateClusterInstanceBody.
        :type volume_size: int
        """
        self._volume_size = volume_size

    @property
    def flavor_type(self):
        r"""Gets the flavor_type of this CreateClusterInstanceBody.

        **参数解释**：节点计费规格模式。 **约束限制**：可选。0 表示按规格（flavor）创建，1 表示按计算单元（CU）模式创建。 **取值范围**：0、1。 **默认取值**：0。

        :return: The flavor_type of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._flavor_type

    @flavor_type.setter
    def flavor_type(self, flavor_type):
        r"""Sets the flavor_type of this CreateClusterInstanceBody.

        **参数解释**：节点计费规格模式。 **约束限制**：可选。0 表示按规格（flavor）创建，1 表示按计算单元（CU）模式创建。 **取值范围**：0、1。 **默认取值**：0。

        :param flavor_type: The flavor_type of this CreateClusterInstanceBody.
        :type flavor_type: str
        """
        self._flavor_type = flavor_type

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, CreateClusterInstanceBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
