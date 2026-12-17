# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClickHouseNodeInfoBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'v_cluster_name': 'str',
        'node_list': 'list[ClickHouseShardInfoBody]'
    }

    attribute_map = {
        'v_cluster_name': 'v_cluster_name',
        'node_list': 'node_list'
    }

    def __init__(self, v_cluster_name=None, node_list=None):
        r"""ClickHouseNodeInfoBody

        The model defined in huaweicloud sdk

        :param v_cluster_name: **参数解释**：ClickHouse 逻辑集群名称。 **约束限制**：不涉及。 **取值范围**：逻辑集群名称，与查询分片信息接口返回的 node_info[].v_cluster_name 一致。 **默认取值**：不涉及。
        :type v_cluster_name: str
        :param node_list: **参数解释**：该逻辑集群下的分片节点列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 1-1024。 **默认取值**：不涉及。
        :type node_list: list[:class:`huaweicloudsdkcloudtable.v3.ClickHouseShardInfoBody`]
        """
        
        

        self._v_cluster_name = None
        self._node_list = None
        self.discriminator = None

        self.v_cluster_name = v_cluster_name
        self.node_list = node_list

    @property
    def v_cluster_name(self):
        r"""Gets the v_cluster_name of this ClickHouseNodeInfoBody.

        **参数解释**：ClickHouse 逻辑集群名称。 **约束限制**：不涉及。 **取值范围**：逻辑集群名称，与查询分片信息接口返回的 node_info[].v_cluster_name 一致。 **默认取值**：不涉及。

        :return: The v_cluster_name of this ClickHouseNodeInfoBody.
        :rtype: str
        """
        return self._v_cluster_name

    @v_cluster_name.setter
    def v_cluster_name(self, v_cluster_name):
        r"""Sets the v_cluster_name of this ClickHouseNodeInfoBody.

        **参数解释**：ClickHouse 逻辑集群名称。 **约束限制**：不涉及。 **取值范围**：逻辑集群名称，与查询分片信息接口返回的 node_info[].v_cluster_name 一致。 **默认取值**：不涉及。

        :param v_cluster_name: The v_cluster_name of this ClickHouseNodeInfoBody.
        :type v_cluster_name: str
        """
        self._v_cluster_name = v_cluster_name

    @property
    def node_list(self):
        r"""Gets the node_list of this ClickHouseNodeInfoBody.

        **参数解释**：该逻辑集群下的分片节点列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 1-1024。 **默认取值**：不涉及。

        :return: The node_list of this ClickHouseNodeInfoBody.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.ClickHouseShardInfoBody`]
        """
        return self._node_list

    @node_list.setter
    def node_list(self, node_list):
        r"""Sets the node_list of this ClickHouseNodeInfoBody.

        **参数解释**：该逻辑集群下的分片节点列表。 **约束限制**：不涉及。 **取值范围**：数组元素个数 1-1024。 **默认取值**：不涉及。

        :param node_list: The node_list of this ClickHouseNodeInfoBody.
        :type node_list: list[:class:`huaweicloudsdkcloudtable.v3.ClickHouseShardInfoBody`]
        """
        self._node_list = node_list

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
        if not isinstance(other, ClickHouseNodeInfoBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
