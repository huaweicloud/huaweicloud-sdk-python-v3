# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClusterInstanceDetail:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_name': 'str',
        'instance_ip': 'str',
        'instance_id': 'str',
        'instance_type': 'str',
        'is_master_node': 'bool',
        'is_last_decommissed': 'bool',
        'last_decommissed_status': 'str'
    }

    attribute_map = {
        'instance_name': 'instance_name',
        'instance_ip': 'instance_ip',
        'instance_id': 'instance_id',
        'instance_type': 'instance_type',
        'is_master_node': 'is_master_node',
        'is_last_decommissed': 'is_last_decommissed',
        'last_decommissed_status': 'last_decommissed_status'
    }

    def __init__(self, instance_name=None, instance_ip=None, instance_id=None, instance_type=None, is_master_node=None, is_last_decommissed=None, last_decommissed_status=None):
        r"""ClusterInstanceDetail

        The model defined in huaweicloud sdk

        :param instance_name: **参数解释**：实例名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type instance_name: str
        :param instance_ip: **参数解释**：实例业务 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及。
        :type instance_ip: str
        :param instance_id: **参数解释**：实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type instance_id: str
        :param instance_type: **参数解释**：节点类型。 **约束限制**：不涉及。 **取值范围**：hmaster 表示 HBase 主节点；regionserver 表示 HBase 数据节点； zookeeper 表示 ZooKeeper 协调节点（HBase 与 ClickHouse 共用）；backend 表示 Doris、StarRocks 的后端节点； frontend 表示 Doris、StarRocks 的前端节点；server 表示 ClickHouse 服务节点。 **默认取值**：不涉及。
        :type instance_type: str
        :param is_master_node: **参数解释**：是否为主节点。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。
        :type is_master_node: bool
        :param is_last_decommissed: **参数解释**：是否参与最近一次缩容。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。
        :type is_last_decommissed: bool
        :param last_decommissed_status: **参数解释**：最近一次缩容的状态。 **约束限制**：不涉及。 **取值范围**：200（缩容成功）、300（缩容失败）。 **默认取值**：不涉及。
        :type last_decommissed_status: str
        """
        
        

        self._instance_name = None
        self._instance_ip = None
        self._instance_id = None
        self._instance_type = None
        self._is_master_node = None
        self._is_last_decommissed = None
        self._last_decommissed_status = None
        self.discriminator = None

        self.instance_name = instance_name
        self.instance_ip = instance_ip
        self.instance_id = instance_id
        self.instance_type = instance_type
        self.is_master_node = is_master_node
        if is_last_decommissed is not None:
            self.is_last_decommissed = is_last_decommissed
        if last_decommissed_status is not None:
            self.last_decommissed_status = last_decommissed_status

    @property
    def instance_name(self):
        r"""Gets the instance_name of this ClusterInstanceDetail.

        **参数解释**：实例名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The instance_name of this ClusterInstanceDetail.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this ClusterInstanceDetail.

        **参数解释**：实例名称。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param instance_name: The instance_name of this ClusterInstanceDetail.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def instance_ip(self):
        r"""Gets the instance_ip of this ClusterInstanceDetail.

        **参数解释**：实例业务 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及。

        :return: The instance_ip of this ClusterInstanceDetail.
        :rtype: str
        """
        return self._instance_ip

    @instance_ip.setter
    def instance_ip(self, instance_ip):
        r"""Sets the instance_ip of this ClusterInstanceDetail.

        **参数解释**：实例业务 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及。

        :param instance_ip: The instance_ip of this ClusterInstanceDetail.
        :type instance_ip: str
        """
        self._instance_ip = instance_ip

    @property
    def instance_id(self):
        r"""Gets the instance_id of this ClusterInstanceDetail.

        **参数解释**：实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The instance_id of this ClusterInstanceDetail.
        :rtype: str
        """
        return self._instance_id

    @instance_id.setter
    def instance_id(self, instance_id):
        r"""Sets the instance_id of this ClusterInstanceDetail.

        **参数解释**：实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param instance_id: The instance_id of this ClusterInstanceDetail.
        :type instance_id: str
        """
        self._instance_id = instance_id

    @property
    def instance_type(self):
        r"""Gets the instance_type of this ClusterInstanceDetail.

        **参数解释**：节点类型。 **约束限制**：不涉及。 **取值范围**：hmaster 表示 HBase 主节点；regionserver 表示 HBase 数据节点； zookeeper 表示 ZooKeeper 协调节点（HBase 与 ClickHouse 共用）；backend 表示 Doris、StarRocks 的后端节点； frontend 表示 Doris、StarRocks 的前端节点；server 表示 ClickHouse 服务节点。 **默认取值**：不涉及。

        :return: The instance_type of this ClusterInstanceDetail.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this ClusterInstanceDetail.

        **参数解释**：节点类型。 **约束限制**：不涉及。 **取值范围**：hmaster 表示 HBase 主节点；regionserver 表示 HBase 数据节点； zookeeper 表示 ZooKeeper 协调节点（HBase 与 ClickHouse 共用）；backend 表示 Doris、StarRocks 的后端节点； frontend 表示 Doris、StarRocks 的前端节点；server 表示 ClickHouse 服务节点。 **默认取值**：不涉及。

        :param instance_type: The instance_type of this ClusterInstanceDetail.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def is_master_node(self):
        r"""Gets the is_master_node of this ClusterInstanceDetail.

        **参数解释**：是否为主节点。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :return: The is_master_node of this ClusterInstanceDetail.
        :rtype: bool
        """
        return self._is_master_node

    @is_master_node.setter
    def is_master_node(self, is_master_node):
        r"""Sets the is_master_node of this ClusterInstanceDetail.

        **参数解释**：是否为主节点。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :param is_master_node: The is_master_node of this ClusterInstanceDetail.
        :type is_master_node: bool
        """
        self._is_master_node = is_master_node

    @property
    def is_last_decommissed(self):
        r"""Gets the is_last_decommissed of this ClusterInstanceDetail.

        **参数解释**：是否参与最近一次缩容。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :return: The is_last_decommissed of this ClusterInstanceDetail.
        :rtype: bool
        """
        return self._is_last_decommissed

    @is_last_decommissed.setter
    def is_last_decommissed(self, is_last_decommissed):
        r"""Sets the is_last_decommissed of this ClusterInstanceDetail.

        **参数解释**：是否参与最近一次缩容。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :param is_last_decommissed: The is_last_decommissed of this ClusterInstanceDetail.
        :type is_last_decommissed: bool
        """
        self._is_last_decommissed = is_last_decommissed

    @property
    def last_decommissed_status(self):
        r"""Gets the last_decommissed_status of this ClusterInstanceDetail.

        **参数解释**：最近一次缩容的状态。 **约束限制**：不涉及。 **取值范围**：200（缩容成功）、300（缩容失败）。 **默认取值**：不涉及。

        :return: The last_decommissed_status of this ClusterInstanceDetail.
        :rtype: str
        """
        return self._last_decommissed_status

    @last_decommissed_status.setter
    def last_decommissed_status(self, last_decommissed_status):
        r"""Sets the last_decommissed_status of this ClusterInstanceDetail.

        **参数解释**：最近一次缩容的状态。 **约束限制**：不涉及。 **取值范围**：200（缩容成功）、300（缩容失败）。 **默认取值**：不涉及。

        :param last_decommissed_status: The last_decommissed_status of this ClusterInstanceDetail.
        :type last_decommissed_status: str
        """
        self._last_decommissed_status = last_decommissed_status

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
        if not isinstance(other, ClusterInstanceDetail):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
