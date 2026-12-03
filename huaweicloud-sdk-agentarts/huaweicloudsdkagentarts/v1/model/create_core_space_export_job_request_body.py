# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreSpaceExportJobRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'format': 'str',
        'bucket': 'str',
        'file_path_prefix': 'str',
        'agency_name': 'str',
        'filters': 'ExportFilterConditions'
    }

    attribute_map = {
        'format': 'format',
        'bucket': 'bucket',
        'file_path_prefix': 'file_path_prefix',
        'agency_name': 'agency_name',
        'filters': 'filters'
    }

    def __init__(self, format=None, bucket=None, file_path_prefix=None, agency_name=None, filters=None):
        r"""CreateCoreSpaceExportJobRequestBody

        The model defined in huaweicloud sdk

        :param format: **参数解释：** 导出格式，当前仅支持 jsonl，默认值为 jsonl。 **约束限制：** 不涉及。 **取值范围：** - jsonl: JSON Lines 格式，每行一个独立 JSON 对象。 **默认取值：** jsonl。 
        :type format: str
        :param bucket: **参数解释：** 用户自建的 OBS 桶名，导出文件将存储到此桶中。 **约束限制：** 需符合 OBS 桶命名规范。 **取值范围：** 长度 3-63 字符。 **默认取值：** 不涉及。 
        :type bucket: str
        :param file_path_prefix: **参数解释：** 用户选择的 OBS 路径前缀（由用户决定存储位置），系统根据用户选择的桶和路径导出文件，导出文件 存储路径为obs://{bucket}/{file_path_prefix}/memories_{job_id}.jsonl,其中job_id为创建导出任务 返回的任务ID。 **约束限制：** 不涉及。 **取值范围：** 长度 1-1024 字符。 **默认取值：** /。 
        :type file_path_prefix: str
        :param agency_name: **参数解释：** IAM 委托名称（必选），用于获取访问用户 OBS 桶的临时凭证。 **约束限制：** 必须是有效的 IAM 委托名称。 **取值范围：** 长度 1-64 字符。 **默认取值：** AgentArtsMemoryImportExportAgency。 
        :type agency_name: str
        :param filters: 
        :type filters: :class:`huaweicloudsdkagentarts.v1.ExportFilterConditions`
        """
        
        

        self._format = None
        self._bucket = None
        self._file_path_prefix = None
        self._agency_name = None
        self._filters = None
        self.discriminator = None

        if format is not None:
            self.format = format
        self.bucket = bucket
        self.file_path_prefix = file_path_prefix
        self.agency_name = agency_name
        if filters is not None:
            self.filters = filters

    @property
    def format(self):
        r"""Gets the format of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** 导出格式，当前仅支持 jsonl，默认值为 jsonl。 **约束限制：** 不涉及。 **取值范围：** - jsonl: JSON Lines 格式，每行一个独立 JSON 对象。 **默认取值：** jsonl。 

        :return: The format of this CreateCoreSpaceExportJobRequestBody.
        :rtype: str
        """
        return self._format

    @format.setter
    def format(self, format):
        r"""Sets the format of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** 导出格式，当前仅支持 jsonl，默认值为 jsonl。 **约束限制：** 不涉及。 **取值范围：** - jsonl: JSON Lines 格式，每行一个独立 JSON 对象。 **默认取值：** jsonl。 

        :param format: The format of this CreateCoreSpaceExportJobRequestBody.
        :type format: str
        """
        self._format = format

    @property
    def bucket(self):
        r"""Gets the bucket of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** 用户自建的 OBS 桶名，导出文件将存储到此桶中。 **约束限制：** 需符合 OBS 桶命名规范。 **取值范围：** 长度 3-63 字符。 **默认取值：** 不涉及。 

        :return: The bucket of this CreateCoreSpaceExportJobRequestBody.
        :rtype: str
        """
        return self._bucket

    @bucket.setter
    def bucket(self, bucket):
        r"""Sets the bucket of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** 用户自建的 OBS 桶名，导出文件将存储到此桶中。 **约束限制：** 需符合 OBS 桶命名规范。 **取值范围：** 长度 3-63 字符。 **默认取值：** 不涉及。 

        :param bucket: The bucket of this CreateCoreSpaceExportJobRequestBody.
        :type bucket: str
        """
        self._bucket = bucket

    @property
    def file_path_prefix(self):
        r"""Gets the file_path_prefix of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** 用户选择的 OBS 路径前缀（由用户决定存储位置），系统根据用户选择的桶和路径导出文件，导出文件 存储路径为obs://{bucket}/{file_path_prefix}/memories_{job_id}.jsonl,其中job_id为创建导出任务 返回的任务ID。 **约束限制：** 不涉及。 **取值范围：** 长度 1-1024 字符。 **默认取值：** /。 

        :return: The file_path_prefix of this CreateCoreSpaceExportJobRequestBody.
        :rtype: str
        """
        return self._file_path_prefix

    @file_path_prefix.setter
    def file_path_prefix(self, file_path_prefix):
        r"""Sets the file_path_prefix of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** 用户选择的 OBS 路径前缀（由用户决定存储位置），系统根据用户选择的桶和路径导出文件，导出文件 存储路径为obs://{bucket}/{file_path_prefix}/memories_{job_id}.jsonl,其中job_id为创建导出任务 返回的任务ID。 **约束限制：** 不涉及。 **取值范围：** 长度 1-1024 字符。 **默认取值：** /。 

        :param file_path_prefix: The file_path_prefix of this CreateCoreSpaceExportJobRequestBody.
        :type file_path_prefix: str
        """
        self._file_path_prefix = file_path_prefix

    @property
    def agency_name(self):
        r"""Gets the agency_name of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** IAM 委托名称（必选），用于获取访问用户 OBS 桶的临时凭证。 **约束限制：** 必须是有效的 IAM 委托名称。 **取值范围：** 长度 1-64 字符。 **默认取值：** AgentArtsMemoryImportExportAgency。 

        :return: The agency_name of this CreateCoreSpaceExportJobRequestBody.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this CreateCoreSpaceExportJobRequestBody.

        **参数解释：** IAM 委托名称（必选），用于获取访问用户 OBS 桶的临时凭证。 **约束限制：** 必须是有效的 IAM 委托名称。 **取值范围：** 长度 1-64 字符。 **默认取值：** AgentArtsMemoryImportExportAgency。 

        :param agency_name: The agency_name of this CreateCoreSpaceExportJobRequestBody.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def filters(self):
        r"""Gets the filters of this CreateCoreSpaceExportJobRequestBody.

        :return: The filters of this CreateCoreSpaceExportJobRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.ExportFilterConditions`
        """
        return self._filters

    @filters.setter
    def filters(self, filters):
        r"""Sets the filters of this CreateCoreSpaceExportJobRequestBody.

        :param filters: The filters of this CreateCoreSpaceExportJobRequestBody.
        :type filters: :class:`huaweicloudsdkagentarts.v1.ExportFilterConditions`
        """
        self._filters = filters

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
        if not isinstance(other, CreateCoreSpaceExportJobRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
