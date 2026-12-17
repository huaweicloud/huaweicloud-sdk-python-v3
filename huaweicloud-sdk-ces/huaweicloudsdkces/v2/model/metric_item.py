# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class MetricItem:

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
        'namespace_label': 'str',
        'dim_name': 'str',
        'dim_name_label': 'str',
        'metric_name': 'str',
        'metric_name_label': 'str',
        'description': 'str',
        'period': 'int',
        'unit': 'str',
        'is_report_continuously': 'bool'
    }

    attribute_map = {
        'namespace': 'namespace',
        'namespace_label': 'namespace_label',
        'dim_name': 'dim_name',
        'dim_name_label': 'dim_name_label',
        'metric_name': 'metric_name',
        'metric_name_label': 'metric_name_label',
        'description': 'description',
        'period': 'period',
        'unit': 'unit',
        'is_report_continuously': 'is_report_continuously'
    }

    def __init__(self, namespace=None, namespace_label=None, dim_name=None, dim_name_label=None, metric_name=None, metric_name_label=None, description=None, period=None, unit=None, is_report_continuously=None):
        r"""MetricItem

        The model defined in huaweicloud sdk

        :param namespace: **参数解释**： 云服务命名空间。 **取值范围**： 字符串类型，长度为3-32个字符。 
        :type namespace: str
        :param namespace_label: **参数解释**： 云服务命名空间国际化词条。 **取值范围**： 字符串类型，长度为1-128个字符。 
        :type namespace_label: str
        :param dim_name: **参数解释**： 维度名：多维度场景时,维度名之间逗号分隔，例如：\&quot;instance_id,node_id\&quot;。 **取值范围**： 字符串类型，长度为1-131个字符。 
        :type dim_name: str
        :param dim_name_label: **参数解释**： 维度名国际化词条。 **取值范围**： 字符串类型，长度为1-515个字符。 
        :type dim_name_label: str
        :param metric_name: **参数解释**： 系统指标名。 **取值范围**： 字符串类型，长度为1-96个字符。 
        :type metric_name: str
        :param metric_name_label: **参数解释**： 系统指标名国际化词条。 **取值范围**： 字符串类型，长度为1-128个字符。 
        :type metric_name_label: str
        :param description: **参数解释**： 系统指标名国际化描述词条。 **取值范围**： 字符串类型，长度为1-512个字符。 
        :type description: str
        :param period: **参数解释**： 指标上周周期，单位：秒。 **取值范围**： - 5: 5秒 - 10: 10秒 - 30: 30秒 - 60: 60秒 - 240: 240秒 - 300: 300秒 - 600: 600秒 - 900: 900秒 - 1800: 1800秒 
        :type period: int
        :param unit: **参数解释**： 指标单位。 **取值范围**： 字符串类型，长度为0-64个字符。 
        :type unit: str
        :param is_report_continuously: **参数解释**  控制指标是否连续上报。true 表示云服务按照配置的周期连续上报监控指标；false 表示云服务非连续周期上报指标。影响监控图表连续性与告警的实时性。  **取值范围**  - true：按上报周期持续上报指标  - false：非周期上报指标 
        :type is_report_continuously: bool
        """
        
        

        self._namespace = None
        self._namespace_label = None
        self._dim_name = None
        self._dim_name_label = None
        self._metric_name = None
        self._metric_name_label = None
        self._description = None
        self._period = None
        self._unit = None
        self._is_report_continuously = None
        self.discriminator = None

        if namespace is not None:
            self.namespace = namespace
        if namespace_label is not None:
            self.namespace_label = namespace_label
        if dim_name is not None:
            self.dim_name = dim_name
        if dim_name_label is not None:
            self.dim_name_label = dim_name_label
        if metric_name is not None:
            self.metric_name = metric_name
        if metric_name_label is not None:
            self.metric_name_label = metric_name_label
        if description is not None:
            self.description = description
        if period is not None:
            self.period = period
        if unit is not None:
            self.unit = unit
        if is_report_continuously is not None:
            self.is_report_continuously = is_report_continuously

    @property
    def namespace(self):
        r"""Gets the namespace of this MetricItem.

        **参数解释**： 云服务命名空间。 **取值范围**： 字符串类型，长度为3-32个字符。 

        :return: The namespace of this MetricItem.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this MetricItem.

        **参数解释**： 云服务命名空间。 **取值范围**： 字符串类型，长度为3-32个字符。 

        :param namespace: The namespace of this MetricItem.
        :type namespace: str
        """
        self._namespace = namespace

    @property
    def namespace_label(self):
        r"""Gets the namespace_label of this MetricItem.

        **参数解释**： 云服务命名空间国际化词条。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :return: The namespace_label of this MetricItem.
        :rtype: str
        """
        return self._namespace_label

    @namespace_label.setter
    def namespace_label(self, namespace_label):
        r"""Sets the namespace_label of this MetricItem.

        **参数解释**： 云服务命名空间国际化词条。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :param namespace_label: The namespace_label of this MetricItem.
        :type namespace_label: str
        """
        self._namespace_label = namespace_label

    @property
    def dim_name(self):
        r"""Gets the dim_name of this MetricItem.

        **参数解释**： 维度名：多维度场景时,维度名之间逗号分隔，例如：\"instance_id,node_id\"。 **取值范围**： 字符串类型，长度为1-131个字符。 

        :return: The dim_name of this MetricItem.
        :rtype: str
        """
        return self._dim_name

    @dim_name.setter
    def dim_name(self, dim_name):
        r"""Sets the dim_name of this MetricItem.

        **参数解释**： 维度名：多维度场景时,维度名之间逗号分隔，例如：\"instance_id,node_id\"。 **取值范围**： 字符串类型，长度为1-131个字符。 

        :param dim_name: The dim_name of this MetricItem.
        :type dim_name: str
        """
        self._dim_name = dim_name

    @property
    def dim_name_label(self):
        r"""Gets the dim_name_label of this MetricItem.

        **参数解释**： 维度名国际化词条。 **取值范围**： 字符串类型，长度为1-515个字符。 

        :return: The dim_name_label of this MetricItem.
        :rtype: str
        """
        return self._dim_name_label

    @dim_name_label.setter
    def dim_name_label(self, dim_name_label):
        r"""Sets the dim_name_label of this MetricItem.

        **参数解释**： 维度名国际化词条。 **取值范围**： 字符串类型，长度为1-515个字符。 

        :param dim_name_label: The dim_name_label of this MetricItem.
        :type dim_name_label: str
        """
        self._dim_name_label = dim_name_label

    @property
    def metric_name(self):
        r"""Gets the metric_name of this MetricItem.

        **参数解释**： 系统指标名。 **取值范围**： 字符串类型，长度为1-96个字符。 

        :return: The metric_name of this MetricItem.
        :rtype: str
        """
        return self._metric_name

    @metric_name.setter
    def metric_name(self, metric_name):
        r"""Sets the metric_name of this MetricItem.

        **参数解释**： 系统指标名。 **取值范围**： 字符串类型，长度为1-96个字符。 

        :param metric_name: The metric_name of this MetricItem.
        :type metric_name: str
        """
        self._metric_name = metric_name

    @property
    def metric_name_label(self):
        r"""Gets the metric_name_label of this MetricItem.

        **参数解释**： 系统指标名国际化词条。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :return: The metric_name_label of this MetricItem.
        :rtype: str
        """
        return self._metric_name_label

    @metric_name_label.setter
    def metric_name_label(self, metric_name_label):
        r"""Sets the metric_name_label of this MetricItem.

        **参数解释**： 系统指标名国际化词条。 **取值范围**： 字符串类型，长度为1-128个字符。 

        :param metric_name_label: The metric_name_label of this MetricItem.
        :type metric_name_label: str
        """
        self._metric_name_label = metric_name_label

    @property
    def description(self):
        r"""Gets the description of this MetricItem.

        **参数解释**： 系统指标名国际化描述词条。 **取值范围**： 字符串类型，长度为1-512个字符。 

        :return: The description of this MetricItem.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this MetricItem.

        **参数解释**： 系统指标名国际化描述词条。 **取值范围**： 字符串类型，长度为1-512个字符。 

        :param description: The description of this MetricItem.
        :type description: str
        """
        self._description = description

    @property
    def period(self):
        r"""Gets the period of this MetricItem.

        **参数解释**： 指标上周周期，单位：秒。 **取值范围**： - 5: 5秒 - 10: 10秒 - 30: 30秒 - 60: 60秒 - 240: 240秒 - 300: 300秒 - 600: 600秒 - 900: 900秒 - 1800: 1800秒 

        :return: The period of this MetricItem.
        :rtype: int
        """
        return self._period

    @period.setter
    def period(self, period):
        r"""Sets the period of this MetricItem.

        **参数解释**： 指标上周周期，单位：秒。 **取值范围**： - 5: 5秒 - 10: 10秒 - 30: 30秒 - 60: 60秒 - 240: 240秒 - 300: 300秒 - 600: 600秒 - 900: 900秒 - 1800: 1800秒 

        :param period: The period of this MetricItem.
        :type period: int
        """
        self._period = period

    @property
    def unit(self):
        r"""Gets the unit of this MetricItem.

        **参数解释**： 指标单位。 **取值范围**： 字符串类型，长度为0-64个字符。 

        :return: The unit of this MetricItem.
        :rtype: str
        """
        return self._unit

    @unit.setter
    def unit(self, unit):
        r"""Sets the unit of this MetricItem.

        **参数解释**： 指标单位。 **取值范围**： 字符串类型，长度为0-64个字符。 

        :param unit: The unit of this MetricItem.
        :type unit: str
        """
        self._unit = unit

    @property
    def is_report_continuously(self):
        r"""Gets the is_report_continuously of this MetricItem.

        **参数解释**  控制指标是否连续上报。true 表示云服务按照配置的周期连续上报监控指标；false 表示云服务非连续周期上报指标。影响监控图表连续性与告警的实时性。  **取值范围**  - true：按上报周期持续上报指标  - false：非周期上报指标 

        :return: The is_report_continuously of this MetricItem.
        :rtype: bool
        """
        return self._is_report_continuously

    @is_report_continuously.setter
    def is_report_continuously(self, is_report_continuously):
        r"""Sets the is_report_continuously of this MetricItem.

        **参数解释**  控制指标是否连续上报。true 表示云服务按照配置的周期连续上报监控指标；false 表示云服务非连续周期上报指标。影响监控图表连续性与告警的实时性。  **取值范围**  - true：按上报周期持续上报指标  - false：非周期上报指标 

        :param is_report_continuously: The is_report_continuously of this MetricItem.
        :type is_report_continuously: bool
        """
        self._is_report_continuously = is_report_continuously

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
        if not isinstance(other, MetricItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
