# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateClusterFlavorRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'instance_type': 'str',
        'x_language': 'str',
        'body': 'UpdateClusterFlavorRequestBody'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'instance_type': 'instance_type',
        'x_language': 'X-Language',
        'body': 'body'
    }

    def __init__(self, cluster_id=None, instance_type=None, x_language=None, body=None):
        r"""UpdateClusterFlavorRequest

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及
        :type cluster_id: str
        :param instance_type: **参数解释**：指定待变更规格的节点类型。 **约束限制**：取值需与集群引擎匹配，否则返回组件名错误。 **取值范围**： - frontend：Doris与StarRocks的FE节点 - backend：Doris与StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - hmaster：HBase的Master节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及
        :type instance_type: str
        :param x_language: **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。
        :type x_language: str
        :param body: Body of the UpdateClusterFlavorRequest
        :type body: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterFlavorRequestBody`
        """
        
        

        self._cluster_id = None
        self._instance_type = None
        self._x_language = None
        self._body = None
        self.discriminator = None

        self.cluster_id = cluster_id
        self.instance_type = instance_type
        if x_language is not None:
            self.x_language = x_language
        if body is not None:
            self.body = body

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this UpdateClusterFlavorRequest.

        **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :return: The cluster_id of this UpdateClusterFlavorRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this UpdateClusterFlavorRequest.

        **参数解释**：集群ID。获取方法，请参见[获取集群ID](cloudtable_api_0016.html)。 **约束限制**：不涉及 **取值范围**：只能由英文字母、数字以及“-”组成，且长度为1-64个字符。 **默认取值**：不涉及

        :param cluster_id: The cluster_id of this UpdateClusterFlavorRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def instance_type(self):
        r"""Gets the instance_type of this UpdateClusterFlavorRequest.

        **参数解释**：指定待变更规格的节点类型。 **约束限制**：取值需与集群引擎匹配，否则返回组件名错误。 **取值范围**： - frontend：Doris与StarRocks的FE节点 - backend：Doris与StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - hmaster：HBase的Master节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及

        :return: The instance_type of this UpdateClusterFlavorRequest.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this UpdateClusterFlavorRequest.

        **参数解释**：指定待变更规格的节点类型。 **约束限制**：取值需与集群引擎匹配，否则返回组件名错误。 **取值范围**： - frontend：Doris与StarRocks的FE节点 - backend：Doris与StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - hmaster：HBase的Master节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及

        :param instance_type: The instance_type of this UpdateClusterFlavorRequest.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def x_language(self):
        r"""Gets the x_language of this UpdateClusterFlavorRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :return: The x_language of this UpdateClusterFlavorRequest.
        :rtype: str
        """
        return self._x_language

    @x_language.setter
    def x_language(self, x_language):
        r"""Sets the x_language of this UpdateClusterFlavorRequest.

        **参数解释**：语言类型。 **约束限制**：不涉及 **取值范围**： - zh-cn：中文 - en-us：英文  **默认取值**：en-us。

        :param x_language: The x_language of this UpdateClusterFlavorRequest.
        :type x_language: str
        """
        self._x_language = x_language

    @property
    def body(self):
        r"""Gets the body of this UpdateClusterFlavorRequest.

        :return: The body of this UpdateClusterFlavorRequest.
        :rtype: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterFlavorRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateClusterFlavorRequest.

        :param body: The body of this UpdateClusterFlavorRequest.
        :type body: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterFlavorRequestBody`
        """
        self._body = body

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
        if not isinstance(other, UpdateClusterFlavorRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
