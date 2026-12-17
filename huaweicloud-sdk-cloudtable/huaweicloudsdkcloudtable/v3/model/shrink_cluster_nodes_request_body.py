# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShrinkClusterNodesRequestBody:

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
        'node_list': 'list[str]',
        'target_node_list': 'list[str]',
        'v_cluster_name': 'str'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'node_list': 'node_list',
        'target_node_list': 'target_node_list',
        'v_cluster_name': 'v_cluster_name'
    }

    def __init__(self, instance_type=None, node_list=None, target_node_list=None, v_cluster_name=None):
        r"""ShrinkClusterNodesRequestBody

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**：缩容的节点类型。 **约束限制**：必填；取值大小写不敏感。 **取值范围**：frontend、backend、regionserver、server。 **默认取值**：不涉及。
        :type instance_type: str
        :param node_list: **参数解释**：待缩容的实例ID列表。 **约束限制**：必填且不能为空；每个实例ID必须是集群中处于可用状态的实例；一次操作最多 50 个节点；集群需处于 ACTIVE 状态。 ClickHouse 集群的节点ID需取自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）， 在该接口返回的目标逻辑集群 node_info[].node_list 中挑选待下线节点，取其 first_node_id 或 second_node_id。 **取值范围**：数组元素个数 1-50。 **默认取值**：不涉及。
        :type node_list: list[str]
        :param target_node_list: **参数解释**：缩容时用于替换的目标节点列表。 **约束限制**：条件必选。 - ClickHouse 集群缩容时必填，元素必须为该集群同组件的现有节点； - 双副本（dual）集群目标节点数还必须为偶数。 - 缺失或为空时请求会被拒绝。 - 其他引擎不要求。 ClickHouse 集群的节点ID同样取自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）返回的 node_info[].node_list， 与 node_list 取自同一目标逻辑集群且不得重叠，双副本按分片成对指定。 **取值范围**：数组元素个数 1-50。 **默认取值**：不涉及。
        :type target_node_list: list[str]
        :param v_cluster_name: **参数解释**：ClickHouse 逻辑集群名称。 **约束限制**：条件必选。 ClickHouse 集群缩容时必填， 取值来自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）返回的 node_info[].v_cluster_name； 未传或不属于允许取值时请求会被拒绝。其他引擎不涉及该参数。 **取值范围**：长度 1-255，取自查询分片信息接口返回的 node_info[].v_cluster_name， 匹配 ^[a-zA-Z0-9\\u4e00-\\u9fa5_.+&#x3D; :@!#-]{0,255}$。 **默认取值**：不涉及，必填。
        :type v_cluster_name: str
        """
        
        

        self._instance_type = None
        self._node_list = None
        self._target_node_list = None
        self._v_cluster_name = None
        self.discriminator = None

        self.instance_type = instance_type
        self.node_list = node_list
        if target_node_list is not None:
            self.target_node_list = target_node_list
        if v_cluster_name is not None:
            self.v_cluster_name = v_cluster_name

    @property
    def instance_type(self):
        r"""Gets the instance_type of this ShrinkClusterNodesRequestBody.

        **参数解释**：缩容的节点类型。 **约束限制**：必填；取值大小写不敏感。 **取值范围**：frontend、backend、regionserver、server。 **默认取值**：不涉及。

        :return: The instance_type of this ShrinkClusterNodesRequestBody.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this ShrinkClusterNodesRequestBody.

        **参数解释**：缩容的节点类型。 **约束限制**：必填；取值大小写不敏感。 **取值范围**：frontend、backend、regionserver、server。 **默认取值**：不涉及。

        :param instance_type: The instance_type of this ShrinkClusterNodesRequestBody.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def node_list(self):
        r"""Gets the node_list of this ShrinkClusterNodesRequestBody.

        **参数解释**：待缩容的实例ID列表。 **约束限制**：必填且不能为空；每个实例ID必须是集群中处于可用状态的实例；一次操作最多 50 个节点；集群需处于 ACTIVE 状态。 ClickHouse 集群的节点ID需取自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）， 在该接口返回的目标逻辑集群 node_info[].node_list 中挑选待下线节点，取其 first_node_id 或 second_node_id。 **取值范围**：数组元素个数 1-50。 **默认取值**：不涉及。

        :return: The node_list of this ShrinkClusterNodesRequestBody.
        :rtype: list[str]
        """
        return self._node_list

    @node_list.setter
    def node_list(self, node_list):
        r"""Sets the node_list of this ShrinkClusterNodesRequestBody.

        **参数解释**：待缩容的实例ID列表。 **约束限制**：必填且不能为空；每个实例ID必须是集群中处于可用状态的实例；一次操作最多 50 个节点；集群需处于 ACTIVE 状态。 ClickHouse 集群的节点ID需取自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）， 在该接口返回的目标逻辑集群 node_info[].node_list 中挑选待下线节点，取其 first_node_id 或 second_node_id。 **取值范围**：数组元素个数 1-50。 **默认取值**：不涉及。

        :param node_list: The node_list of this ShrinkClusterNodesRequestBody.
        :type node_list: list[str]
        """
        self._node_list = node_list

    @property
    def target_node_list(self):
        r"""Gets the target_node_list of this ShrinkClusterNodesRequestBody.

        **参数解释**：缩容时用于替换的目标节点列表。 **约束限制**：条件必选。 - ClickHouse 集群缩容时必填，元素必须为该集群同组件的现有节点； - 双副本（dual）集群目标节点数还必须为偶数。 - 缺失或为空时请求会被拒绝。 - 其他引擎不要求。 ClickHouse 集群的节点ID同样取自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）返回的 node_info[].node_list， 与 node_list 取自同一目标逻辑集群且不得重叠，双副本按分片成对指定。 **取值范围**：数组元素个数 1-50。 **默认取值**：不涉及。

        :return: The target_node_list of this ShrinkClusterNodesRequestBody.
        :rtype: list[str]
        """
        return self._target_node_list

    @target_node_list.setter
    def target_node_list(self, target_node_list):
        r"""Sets the target_node_list of this ShrinkClusterNodesRequestBody.

        **参数解释**：缩容时用于替换的目标节点列表。 **约束限制**：条件必选。 - ClickHouse 集群缩容时必填，元素必须为该集群同组件的现有节点； - 双副本（dual）集群目标节点数还必须为偶数。 - 缺失或为空时请求会被拒绝。 - 其他引擎不要求。 ClickHouse 集群的节点ID同样取自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）返回的 node_info[].node_list， 与 node_list 取自同一目标逻辑集群且不得重叠，双副本按分片成对指定。 **取值范围**：数组元素个数 1-50。 **默认取值**：不涉及。

        :param target_node_list: The target_node_list of this ShrinkClusterNodesRequestBody.
        :type target_node_list: list[str]
        """
        self._target_node_list = target_node_list

    @property
    def v_cluster_name(self):
        r"""Gets the v_cluster_name of this ShrinkClusterNodesRequestBody.

        **参数解释**：ClickHouse 逻辑集群名称。 **约束限制**：条件必选。 ClickHouse 集群缩容时必填， 取值来自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）返回的 node_info[].v_cluster_name； 未传或不属于允许取值时请求会被拒绝。其他引擎不涉及该参数。 **取值范围**：长度 1-255，取自查询分片信息接口返回的 node_info[].v_cluster_name， 匹配 ^[a-zA-Z0-9\\u4e00-\\u9fa5_.+= :@!#-]{0,255}$。 **默认取值**：不涉及，必填。

        :return: The v_cluster_name of this ShrinkClusterNodesRequestBody.
        :rtype: str
        """
        return self._v_cluster_name

    @v_cluster_name.setter
    def v_cluster_name(self, v_cluster_name):
        r"""Sets the v_cluster_name of this ShrinkClusterNodesRequestBody.

        **参数解释**：ClickHouse 逻辑集群名称。 **约束限制**：条件必选。 ClickHouse 集群缩容时必填， 取值来自查询分片信息接口（GET /v3/{project_id}/clusters/{cluster_id}/shard-info）返回的 node_info[].v_cluster_name； 未传或不属于允许取值时请求会被拒绝。其他引擎不涉及该参数。 **取值范围**：长度 1-255，取自查询分片信息接口返回的 node_info[].v_cluster_name， 匹配 ^[a-zA-Z0-9\\u4e00-\\u9fa5_.+= :@!#-]{0,255}$。 **默认取值**：不涉及，必填。

        :param v_cluster_name: The v_cluster_name of this ShrinkClusterNodesRequestBody.
        :type v_cluster_name: str
        """
        self._v_cluster_name = v_cluster_name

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
        if not isinstance(other, ShrinkClusterNodesRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
