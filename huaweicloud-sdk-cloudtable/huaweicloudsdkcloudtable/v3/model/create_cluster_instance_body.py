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

        :param instance_type: **参数解释**：节点类型。 **约束限制**：取值随引擎不同，需与集群引擎匹配。 **取值范围**：HBase取hmaster、regionserver。Doris和StarRocks均取frontend、backend。ClickHouse取server、zookeeper。 **默认取值**：不涉及
        :type instance_type: str
        :param instance_num: **参数解释**：节点数量。 **约束限制**：具体上下限由所选引擎与节点类型决定。创建时按引擎校验：Doris与StarRocks的FE、BE下限为3；ClickHouse的Server下限为2。各引擎的上限受账号配额限制，最大不超过100。不同引擎对副本数有奇偶要求，不满足时创建失败。 **取值范围**：1-100。 **默认取值**：不涉及
        :type instance_num: int
        :param flavor: **参数解释**：节点规格，例如8U32G、16U64G。 **约束限制**：不涉及 **取值范围**：不涉及 **默认取值**：不涉及
        :type flavor: str
        :param volume_type: **参数解释**：磁盘类型。 **约束限制**：条件必选，按节点类型与规格判定。HBase的HMaster不需要设置该字段。 **取值范围**：COMMON：普通IOHIGH：高IONORMALHIGH：通用型SSDULTRAHIGH：超高IOEXTREMEHIGH：极速型SSD **默认取值**：不涉及
        :type volume_type: str
        :param volume_size: **参数解释**：单节点磁盘大小，单位GB。 **约束限制**：HBase的HMaster不需要设置该字段。创建时按引擎与节点类型校验上下限： - Doris和StarRocks的FE节点为200-2000 - Doris和StarRocks的BE节点为400-账号配额上限 - ClickHouse的Server为500-账号配额上限 - ClickHouse的ZooKeeper不超过1000 - HBase的RegionServer不超过30000  超出范围时创建失败。 **取值范围**：1-30000，必须为100的整数倍，实际取值受上述引擎与节点类型约束。 **默认取值**：不涉及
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
        if volume_size is not None:
            self.volume_size = volume_size
        if flavor_type is not None:
            self.flavor_type = flavor_type

    @property
    def instance_type(self):
        r"""Gets the instance_type of this CreateClusterInstanceBody.

        **参数解释**：节点类型。 **约束限制**：取值随引擎不同，需与集群引擎匹配。 **取值范围**：HBase取hmaster、regionserver。Doris和StarRocks均取frontend、backend。ClickHouse取server、zookeeper。 **默认取值**：不涉及

        :return: The instance_type of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this CreateClusterInstanceBody.

        **参数解释**：节点类型。 **约束限制**：取值随引擎不同，需与集群引擎匹配。 **取值范围**：HBase取hmaster、regionserver。Doris和StarRocks均取frontend、backend。ClickHouse取server、zookeeper。 **默认取值**：不涉及

        :param instance_type: The instance_type of this CreateClusterInstanceBody.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def instance_num(self):
        r"""Gets the instance_num of this CreateClusterInstanceBody.

        **参数解释**：节点数量。 **约束限制**：具体上下限由所选引擎与节点类型决定。创建时按引擎校验：Doris与StarRocks的FE、BE下限为3；ClickHouse的Server下限为2。各引擎的上限受账号配额限制，最大不超过100。不同引擎对副本数有奇偶要求，不满足时创建失败。 **取值范围**：1-100。 **默认取值**：不涉及

        :return: The instance_num of this CreateClusterInstanceBody.
        :rtype: int
        """
        return self._instance_num

    @instance_num.setter
    def instance_num(self, instance_num):
        r"""Sets the instance_num of this CreateClusterInstanceBody.

        **参数解释**：节点数量。 **约束限制**：具体上下限由所选引擎与节点类型决定。创建时按引擎校验：Doris与StarRocks的FE、BE下限为3；ClickHouse的Server下限为2。各引擎的上限受账号配额限制，最大不超过100。不同引擎对副本数有奇偶要求，不满足时创建失败。 **取值范围**：1-100。 **默认取值**：不涉及

        :param instance_num: The instance_num of this CreateClusterInstanceBody.
        :type instance_num: int
        """
        self._instance_num = instance_num

    @property
    def flavor(self):
        r"""Gets the flavor of this CreateClusterInstanceBody.

        **参数解释**：节点规格，例如8U32G、16U64G。 **约束限制**：不涉及 **取值范围**：不涉及 **默认取值**：不涉及

        :return: The flavor of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._flavor

    @flavor.setter
    def flavor(self, flavor):
        r"""Sets the flavor of this CreateClusterInstanceBody.

        **参数解释**：节点规格，例如8U32G、16U64G。 **约束限制**：不涉及 **取值范围**：不涉及 **默认取值**：不涉及

        :param flavor: The flavor of this CreateClusterInstanceBody.
        :type flavor: str
        """
        self._flavor = flavor

    @property
    def volume_type(self):
        r"""Gets the volume_type of this CreateClusterInstanceBody.

        **参数解释**：磁盘类型。 **约束限制**：条件必选，按节点类型与规格判定。HBase的HMaster不需要设置该字段。 **取值范围**：COMMON：普通IOHIGH：高IONORMALHIGH：通用型SSDULTRAHIGH：超高IOEXTREMEHIGH：极速型SSD **默认取值**：不涉及

        :return: The volume_type of this CreateClusterInstanceBody.
        :rtype: str
        """
        return self._volume_type

    @volume_type.setter
    def volume_type(self, volume_type):
        r"""Sets the volume_type of this CreateClusterInstanceBody.

        **参数解释**：磁盘类型。 **约束限制**：条件必选，按节点类型与规格判定。HBase的HMaster不需要设置该字段。 **取值范围**：COMMON：普通IOHIGH：高IONORMALHIGH：通用型SSDULTRAHIGH：超高IOEXTREMEHIGH：极速型SSD **默认取值**：不涉及

        :param volume_type: The volume_type of this CreateClusterInstanceBody.
        :type volume_type: str
        """
        self._volume_type = volume_type

    @property
    def volume_size(self):
        r"""Gets the volume_size of this CreateClusterInstanceBody.

        **参数解释**：单节点磁盘大小，单位GB。 **约束限制**：HBase的HMaster不需要设置该字段。创建时按引擎与节点类型校验上下限： - Doris和StarRocks的FE节点为200-2000 - Doris和StarRocks的BE节点为400-账号配额上限 - ClickHouse的Server为500-账号配额上限 - ClickHouse的ZooKeeper不超过1000 - HBase的RegionServer不超过30000  超出范围时创建失败。 **取值范围**：1-30000，必须为100的整数倍，实际取值受上述引擎与节点类型约束。 **默认取值**：不涉及

        :return: The volume_size of this CreateClusterInstanceBody.
        :rtype: int
        """
        return self._volume_size

    @volume_size.setter
    def volume_size(self, volume_size):
        r"""Sets the volume_size of this CreateClusterInstanceBody.

        **参数解释**：单节点磁盘大小，单位GB。 **约束限制**：HBase的HMaster不需要设置该字段。创建时按引擎与节点类型校验上下限： - Doris和StarRocks的FE节点为200-2000 - Doris和StarRocks的BE节点为400-账号配额上限 - ClickHouse的Server为500-账号配额上限 - ClickHouse的ZooKeeper不超过1000 - HBase的RegionServer不超过30000  超出范围时创建失败。 **取值范围**：1-30000，必须为100的整数倍，实际取值受上述引擎与节点类型约束。 **默认取值**：不涉及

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
