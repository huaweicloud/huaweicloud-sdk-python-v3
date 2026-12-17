# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListSimpleTopNDimsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'namespace': 'str',
        'metric_name': 'str',
        'filter_dims': 'str',
        'timestamp': 'str',
        'top_n': 'int'
    }

    attribute_map = {
        'namespace': 'namespace',
        'metric_name': 'metric_name',
        'filter_dims': 'filter_dims',
        'timestamp': 'timestamp',
        'top_n': 'top_n'
    }

    def __init__(self, namespace=None, metric_name=None, filter_dims=None, timestamp=None, top_n=None):
        r"""ListSimpleTopNDimsRequest

        The model defined in huaweicloud sdk

        :param namespace: **参数解释**： 命名空间。 **约束限制**： 不涉及 **取值范围**： - SYS.NAT：NAT网关 - SYS.DCAAS：云专线 **默认取值**： 不涉及 
        :type namespace: str
        :param metric_name: **参数解释**： 资源的监控指标ID。 NAT网关指标ID请参见：[[NAT网关监控指标说明](https://support.huaweicloud.com/usermanual-natgateway/nat_ces_0002.html)](tag:hc)[[NAT网关监控指标说明](https://support.huaweicloud.com/intl/zh-cn/usermanual-natgateway/nat_ces_0002.html)](tag:hk)[《NAT网关用户指南》中“NAT网关监控指标说明”章节](tag:ax)。 云专线的指标ID请参见：[[支持的基础监控指标](https://support.huaweicloud.com/usermanual-dc/dc_04_0802.html)](tag:hc)[[支持的基础监控指标](https://support.huaweicloud.com/intl/zh-cn/usermanual-dc/dc_04_0802.html)](tag:hk)[《云专线用户指南》中“支持的基础监控指标”章节](tag:ax)。 **约束限制**： 不涉及 **取值范围**： NAT网关与云专线支持的指标ID。 **默认取值**： 不涉及 
        :type metric_name: str
        :param filter_dims: **参数解释**： 资源所属维度，多维度逗号分隔，格式为dimName1:dimValue1,dimName2:dimValue2, 如nat_gateway_id:6f3c6f91-4b24-4e1b-b7d1-a94ac1cb011d。 NAT网关支持的维度请参见：[[NAT网关监控指标说明](https://support.huaweicloud.com/usermanual-natgateway/nat_ces_0002.html)](tag:hc)[[NAT网关监控指标说明](https://support.huaweicloud.com/intl/zh-cn/usermanual-natgateway/nat_ces_0002.html)](tag:hk)[《NAT网关用户指南》中“NAT网关监控指标说明”章节](tag:ax) 云专线支持的维度请参见：[[支持的基础监控指标](https://support.huaweicloud.com/usermanual-dc/dc_04_0802.html)](tag:hc)[[支持的基础监控指标](https://support.huaweicloud.com/intl/zh-cn/usermanual-dc/dc_04_0802.html)](tag:hk)[《云专线用户指南》中“支持的基础监控指标”章节](tag:ax) **约束限制**： 不涉及 **取值范围**： NAT网关和云专线支持的维度。 **默认取值**： 不涉及 
        :type filter_dims: str
        :param timestamp: **参数解释**： 查询TopN数据的时间点，UNIX时间戳，单位毫秒，示例：1785837834807。  **约束限制**： 不涉及 **取值范围**： 毫秒级时间戳，范围为0到9999999999999的字符串。 **默认取值**： 不涉及 
        :type timestamp: str
        :param top_n: **参数解释**： top排序值。 **约束限制**： 不涉及 **取值范围**： 1到200 **默认取值**： 200 
        :type top_n: int
        """
        
        

        self._namespace = None
        self._metric_name = None
        self._filter_dims = None
        self._timestamp = None
        self._top_n = None
        self.discriminator = None

        self.namespace = namespace
        self.metric_name = metric_name
        self.filter_dims = filter_dims
        self.timestamp = timestamp
        if top_n is not None:
            self.top_n = top_n

    @property
    def namespace(self):
        r"""Gets the namespace of this ListSimpleTopNDimsRequest.

        **参数解释**： 命名空间。 **约束限制**： 不涉及 **取值范围**： - SYS.NAT：NAT网关 - SYS.DCAAS：云专线 **默认取值**： 不涉及 

        :return: The namespace of this ListSimpleTopNDimsRequest.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this ListSimpleTopNDimsRequest.

        **参数解释**： 命名空间。 **约束限制**： 不涉及 **取值范围**： - SYS.NAT：NAT网关 - SYS.DCAAS：云专线 **默认取值**： 不涉及 

        :param namespace: The namespace of this ListSimpleTopNDimsRequest.
        :type namespace: str
        """
        self._namespace = namespace

    @property
    def metric_name(self):
        r"""Gets the metric_name of this ListSimpleTopNDimsRequest.

        **参数解释**： 资源的监控指标ID。 NAT网关指标ID请参见：[[NAT网关监控指标说明](https://support.huaweicloud.com/usermanual-natgateway/nat_ces_0002.html)](tag:hc)[[NAT网关监控指标说明](https://support.huaweicloud.com/intl/zh-cn/usermanual-natgateway/nat_ces_0002.html)](tag:hk)[《NAT网关用户指南》中“NAT网关监控指标说明”章节](tag:ax)。 云专线的指标ID请参见：[[支持的基础监控指标](https://support.huaweicloud.com/usermanual-dc/dc_04_0802.html)](tag:hc)[[支持的基础监控指标](https://support.huaweicloud.com/intl/zh-cn/usermanual-dc/dc_04_0802.html)](tag:hk)[《云专线用户指南》中“支持的基础监控指标”章节](tag:ax)。 **约束限制**： 不涉及 **取值范围**： NAT网关与云专线支持的指标ID。 **默认取值**： 不涉及 

        :return: The metric_name of this ListSimpleTopNDimsRequest.
        :rtype: str
        """
        return self._metric_name

    @metric_name.setter
    def metric_name(self, metric_name):
        r"""Sets the metric_name of this ListSimpleTopNDimsRequest.

        **参数解释**： 资源的监控指标ID。 NAT网关指标ID请参见：[[NAT网关监控指标说明](https://support.huaweicloud.com/usermanual-natgateway/nat_ces_0002.html)](tag:hc)[[NAT网关监控指标说明](https://support.huaweicloud.com/intl/zh-cn/usermanual-natgateway/nat_ces_0002.html)](tag:hk)[《NAT网关用户指南》中“NAT网关监控指标说明”章节](tag:ax)。 云专线的指标ID请参见：[[支持的基础监控指标](https://support.huaweicloud.com/usermanual-dc/dc_04_0802.html)](tag:hc)[[支持的基础监控指标](https://support.huaweicloud.com/intl/zh-cn/usermanual-dc/dc_04_0802.html)](tag:hk)[《云专线用户指南》中“支持的基础监控指标”章节](tag:ax)。 **约束限制**： 不涉及 **取值范围**： NAT网关与云专线支持的指标ID。 **默认取值**： 不涉及 

        :param metric_name: The metric_name of this ListSimpleTopNDimsRequest.
        :type metric_name: str
        """
        self._metric_name = metric_name

    @property
    def filter_dims(self):
        r"""Gets the filter_dims of this ListSimpleTopNDimsRequest.

        **参数解释**： 资源所属维度，多维度逗号分隔，格式为dimName1:dimValue1,dimName2:dimValue2, 如nat_gateway_id:6f3c6f91-4b24-4e1b-b7d1-a94ac1cb011d。 NAT网关支持的维度请参见：[[NAT网关监控指标说明](https://support.huaweicloud.com/usermanual-natgateway/nat_ces_0002.html)](tag:hc)[[NAT网关监控指标说明](https://support.huaweicloud.com/intl/zh-cn/usermanual-natgateway/nat_ces_0002.html)](tag:hk)[《NAT网关用户指南》中“NAT网关监控指标说明”章节](tag:ax) 云专线支持的维度请参见：[[支持的基础监控指标](https://support.huaweicloud.com/usermanual-dc/dc_04_0802.html)](tag:hc)[[支持的基础监控指标](https://support.huaweicloud.com/intl/zh-cn/usermanual-dc/dc_04_0802.html)](tag:hk)[《云专线用户指南》中“支持的基础监控指标”章节](tag:ax) **约束限制**： 不涉及 **取值范围**： NAT网关和云专线支持的维度。 **默认取值**： 不涉及 

        :return: The filter_dims of this ListSimpleTopNDimsRequest.
        :rtype: str
        """
        return self._filter_dims

    @filter_dims.setter
    def filter_dims(self, filter_dims):
        r"""Sets the filter_dims of this ListSimpleTopNDimsRequest.

        **参数解释**： 资源所属维度，多维度逗号分隔，格式为dimName1:dimValue1,dimName2:dimValue2, 如nat_gateway_id:6f3c6f91-4b24-4e1b-b7d1-a94ac1cb011d。 NAT网关支持的维度请参见：[[NAT网关监控指标说明](https://support.huaweicloud.com/usermanual-natgateway/nat_ces_0002.html)](tag:hc)[[NAT网关监控指标说明](https://support.huaweicloud.com/intl/zh-cn/usermanual-natgateway/nat_ces_0002.html)](tag:hk)[《NAT网关用户指南》中“NAT网关监控指标说明”章节](tag:ax) 云专线支持的维度请参见：[[支持的基础监控指标](https://support.huaweicloud.com/usermanual-dc/dc_04_0802.html)](tag:hc)[[支持的基础监控指标](https://support.huaweicloud.com/intl/zh-cn/usermanual-dc/dc_04_0802.html)](tag:hk)[《云专线用户指南》中“支持的基础监控指标”章节](tag:ax) **约束限制**： 不涉及 **取值范围**： NAT网关和云专线支持的维度。 **默认取值**： 不涉及 

        :param filter_dims: The filter_dims of this ListSimpleTopNDimsRequest.
        :type filter_dims: str
        """
        self._filter_dims = filter_dims

    @property
    def timestamp(self):
        r"""Gets the timestamp of this ListSimpleTopNDimsRequest.

        **参数解释**： 查询TopN数据的时间点，UNIX时间戳，单位毫秒，示例：1785837834807。  **约束限制**： 不涉及 **取值范围**： 毫秒级时间戳，范围为0到9999999999999的字符串。 **默认取值**： 不涉及 

        :return: The timestamp of this ListSimpleTopNDimsRequest.
        :rtype: str
        """
        return self._timestamp

    @timestamp.setter
    def timestamp(self, timestamp):
        r"""Sets the timestamp of this ListSimpleTopNDimsRequest.

        **参数解释**： 查询TopN数据的时间点，UNIX时间戳，单位毫秒，示例：1785837834807。  **约束限制**： 不涉及 **取值范围**： 毫秒级时间戳，范围为0到9999999999999的字符串。 **默认取值**： 不涉及 

        :param timestamp: The timestamp of this ListSimpleTopNDimsRequest.
        :type timestamp: str
        """
        self._timestamp = timestamp

    @property
    def top_n(self):
        r"""Gets the top_n of this ListSimpleTopNDimsRequest.

        **参数解释**： top排序值。 **约束限制**： 不涉及 **取值范围**： 1到200 **默认取值**： 200 

        :return: The top_n of this ListSimpleTopNDimsRequest.
        :rtype: int
        """
        return self._top_n

    @top_n.setter
    def top_n(self, top_n):
        r"""Sets the top_n of this ListSimpleTopNDimsRequest.

        **参数解释**： top排序值。 **约束限制**： 不涉及 **取值范围**： 1到200 **默认取值**： 200 

        :param top_n: The top_n of this ListSimpleTopNDimsRequest.
        :type top_n: int
        """
        self._top_n = top_n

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
        if not isinstance(other, ListSimpleTopNDimsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
