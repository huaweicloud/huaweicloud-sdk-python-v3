# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClickHouseShardInfoBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'first_node_ip': 'str',
        'first_node_name': 'str',
        'first_node_id': 'str',
        'second_node_ip': 'str',
        'second_node_name': 'str',
        'second_node_id': 'str',
        'last_decommissed_status': 'str',
        'is_last_decommissed': 'bool',
        'is_target_node': 'bool'
    }

    attribute_map = {
        'first_node_ip': 'first_node_ip',
        'first_node_name': 'first_node_name',
        'first_node_id': 'first_node_id',
        'second_node_ip': 'second_node_ip',
        'second_node_name': 'second_node_name',
        'second_node_id': 'second_node_id',
        'last_decommissed_status': 'last_decommissed_status',
        'is_last_decommissed': 'is_last_decommissed',
        'is_target_node': 'is_target_node'
    }

    def __init__(self, first_node_ip=None, first_node_name=None, first_node_id=None, second_node_ip=None, second_node_name=None, second_node_id=None, last_decommissed_status=None, is_last_decommissed=None, is_target_node=None):
        r"""ClickHouseShardInfoBody

        The model defined in huaweicloud sdk

        :param first_node_ip: **参数解释**：分片第一个节点的 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及。
        :type first_node_ip: str
        :param first_node_name: **参数解释**：分片第一个节点的节点名。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及。
        :type first_node_name: str
        :param first_node_id: **参数解释**：分片第一个节点的实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。
        :type first_node_id: str
        :param second_node_ip: **参数解释**：分片第二个节点的 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及，单副本部署不返回。
        :type second_node_ip: str
        :param second_node_name: **参数解释**：分片第二个节点的节点名。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及，单副本部署不返回。
        :type second_node_name: str
        :param second_node_id: **参数解释**：分片第二个节点的实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及，单副本部署不返回。
        :type second_node_id: str
        :param last_decommissed_status: **参数解释**：最近一次缩容的状态。 **约束限制**：不涉及。 **取值范围**：100（缩容中）、150（等待校验）、200（缩容成功）、300（缩容失败）。 **默认取值**：不涉及，无缩容记录时为空串。
        :type last_decommissed_status: str
        :param is_last_decommissed: **参数解释**：该分片节点是否参与最近一次缩容。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。
        :type is_last_decommissed: bool
        :param is_target_node: **参数解释**：该分片节点是否为缩容的目标节点。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。
        :type is_target_node: bool
        """
        
        

        self._first_node_ip = None
        self._first_node_name = None
        self._first_node_id = None
        self._second_node_ip = None
        self._second_node_name = None
        self._second_node_id = None
        self._last_decommissed_status = None
        self._is_last_decommissed = None
        self._is_target_node = None
        self.discriminator = None

        self.first_node_ip = first_node_ip
        self.first_node_name = first_node_name
        self.first_node_id = first_node_id
        if second_node_ip is not None:
            self.second_node_ip = second_node_ip
        if second_node_name is not None:
            self.second_node_name = second_node_name
        if second_node_id is not None:
            self.second_node_id = second_node_id
        if last_decommissed_status is not None:
            self.last_decommissed_status = last_decommissed_status
        if is_last_decommissed is not None:
            self.is_last_decommissed = is_last_decommissed
        if is_target_node is not None:
            self.is_target_node = is_target_node

    @property
    def first_node_ip(self):
        r"""Gets the first_node_ip of this ClickHouseShardInfoBody.

        **参数解释**：分片第一个节点的 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及。

        :return: The first_node_ip of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._first_node_ip

    @first_node_ip.setter
    def first_node_ip(self, first_node_ip):
        r"""Sets the first_node_ip of this ClickHouseShardInfoBody.

        **参数解释**：分片第一个节点的 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及。

        :param first_node_ip: The first_node_ip of this ClickHouseShardInfoBody.
        :type first_node_ip: str
        """
        self._first_node_ip = first_node_ip

    @property
    def first_node_name(self):
        r"""Gets the first_node_name of this ClickHouseShardInfoBody.

        **参数解释**：分片第一个节点的节点名。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及。

        :return: The first_node_name of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._first_node_name

    @first_node_name.setter
    def first_node_name(self, first_node_name):
        r"""Sets the first_node_name of this ClickHouseShardInfoBody.

        **参数解释**：分片第一个节点的节点名。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及。

        :param first_node_name: The first_node_name of this ClickHouseShardInfoBody.
        :type first_node_name: str
        """
        self._first_node_name = first_node_name

    @property
    def first_node_id(self):
        r"""Gets the first_node_id of this ClickHouseShardInfoBody.

        **参数解释**：分片第一个节点的实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :return: The first_node_id of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._first_node_id

    @first_node_id.setter
    def first_node_id(self, first_node_id):
        r"""Sets the first_node_id of this ClickHouseShardInfoBody.

        **参数解释**：分片第一个节点的实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及。

        :param first_node_id: The first_node_id of this ClickHouseShardInfoBody.
        :type first_node_id: str
        """
        self._first_node_id = first_node_id

    @property
    def second_node_ip(self):
        r"""Gets the second_node_ip of this ClickHouseShardInfoBody.

        **参数解释**：分片第二个节点的 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及，单副本部署不返回。

        :return: The second_node_ip of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._second_node_ip

    @second_node_ip.setter
    def second_node_ip(self, second_node_ip):
        r"""Sets the second_node_ip of this ClickHouseShardInfoBody.

        **参数解释**：分片第二个节点的 IP。 **约束限制**：不涉及。 **取值范围**：IPv4 点分十进制地址。 **默认取值**：不涉及，单副本部署不返回。

        :param second_node_ip: The second_node_ip of this ClickHouseShardInfoBody.
        :type second_node_ip: str
        """
        self._second_node_ip = second_node_ip

    @property
    def second_node_name(self):
        r"""Gets the second_node_name of this ClickHouseShardInfoBody.

        **参数解释**：分片第二个节点的节点名。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及，单副本部署不返回。

        :return: The second_node_name of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._second_node_name

    @second_node_name.setter
    def second_node_name(self, second_node_name):
        r"""Sets the second_node_name of this ClickHouseShardInfoBody.

        **参数解释**：分片第二个节点的节点名。 **约束限制**：不涉及。 **取值范围**：长度 1-255 个字符。 **默认取值**：不涉及，单副本部署不返回。

        :param second_node_name: The second_node_name of this ClickHouseShardInfoBody.
        :type second_node_name: str
        """
        self._second_node_name = second_node_name

    @property
    def second_node_id(self):
        r"""Gets the second_node_id of this ClickHouseShardInfoBody.

        **参数解释**：分片第二个节点的实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及，单副本部署不返回。

        :return: The second_node_id of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._second_node_id

    @second_node_id.setter
    def second_node_id(self, second_node_id):
        r"""Sets the second_node_id of this ClickHouseShardInfoBody.

        **参数解释**：分片第二个节点的实例ID。 **约束限制**：不涉及。 **取值范围**：长度 1-64 个字符。 **默认取值**：不涉及，单副本部署不返回。

        :param second_node_id: The second_node_id of this ClickHouseShardInfoBody.
        :type second_node_id: str
        """
        self._second_node_id = second_node_id

    @property
    def last_decommissed_status(self):
        r"""Gets the last_decommissed_status of this ClickHouseShardInfoBody.

        **参数解释**：最近一次缩容的状态。 **约束限制**：不涉及。 **取值范围**：100（缩容中）、150（等待校验）、200（缩容成功）、300（缩容失败）。 **默认取值**：不涉及，无缩容记录时为空串。

        :return: The last_decommissed_status of this ClickHouseShardInfoBody.
        :rtype: str
        """
        return self._last_decommissed_status

    @last_decommissed_status.setter
    def last_decommissed_status(self, last_decommissed_status):
        r"""Sets the last_decommissed_status of this ClickHouseShardInfoBody.

        **参数解释**：最近一次缩容的状态。 **约束限制**：不涉及。 **取值范围**：100（缩容中）、150（等待校验）、200（缩容成功）、300（缩容失败）。 **默认取值**：不涉及，无缩容记录时为空串。

        :param last_decommissed_status: The last_decommissed_status of this ClickHouseShardInfoBody.
        :type last_decommissed_status: str
        """
        self._last_decommissed_status = last_decommissed_status

    @property
    def is_last_decommissed(self):
        r"""Gets the is_last_decommissed of this ClickHouseShardInfoBody.

        **参数解释**：该分片节点是否参与最近一次缩容。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :return: The is_last_decommissed of this ClickHouseShardInfoBody.
        :rtype: bool
        """
        return self._is_last_decommissed

    @is_last_decommissed.setter
    def is_last_decommissed(self, is_last_decommissed):
        r"""Sets the is_last_decommissed of this ClickHouseShardInfoBody.

        **参数解释**：该分片节点是否参与最近一次缩容。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :param is_last_decommissed: The is_last_decommissed of this ClickHouseShardInfoBody.
        :type is_last_decommissed: bool
        """
        self._is_last_decommissed = is_last_decommissed

    @property
    def is_target_node(self):
        r"""Gets the is_target_node of this ClickHouseShardInfoBody.

        **参数解释**：该分片节点是否为缩容的目标节点。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :return: The is_target_node of this ClickHouseShardInfoBody.
        :rtype: bool
        """
        return self._is_target_node

    @is_target_node.setter
    def is_target_node(self, is_target_node):
        r"""Sets the is_target_node of this ClickHouseShardInfoBody.

        **参数解释**：该分片节点是否为缩容的目标节点。 **约束限制**：不涉及。 **取值范围**：true、false。 **默认取值**：false。

        :param is_target_node: The is_target_node of this ClickHouseShardInfoBody.
        :type is_target_node: bool
        """
        self._is_target_node = is_target_node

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
        if not isinstance(other, ClickHouseShardInfoBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
