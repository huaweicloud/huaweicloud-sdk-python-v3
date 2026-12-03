# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResetCoreSpaceApiKeyResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'job_name': 'str',
        'status': 'str',
        'space_id': 'str',
        'error_code': 'str',
        'error_msg': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'ext': 'dict(str, object)',
        'key_id': 'str',
        'api_key': 'str'
    }

    attribute_map = {
        'id': 'id',
        'job_name': 'job_name',
        'status': 'status',
        'space_id': 'space_id',
        'error_code': 'error_code',
        'error_msg': 'error_msg',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'ext': 'ext',
        'key_id': 'key_id',
        'api_key': 'api_key'
    }

    def __init__(self, id=None, job_name=None, status=None, space_id=None, error_code=None, error_msg=None, created_at=None, updated_at=None, ext=None, key_id=None, api_key=None):
        r"""ResetCoreSpaceApiKeyResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释：** 异步任务 ID，唯一标识一个异步任务，可通过创建异步任务的接口返回获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type id: str
        :param job_name: **参数解释：** 异步任务名称，标识任务的类型。 **约束限制：** 不涉及。 **取值范围：** - create_space: 创建记忆库 - update_network: 更新网络配置 - import_memories: 记忆导入任务 - export_memories: 记忆导出任务 **默认取值：** 不涉及。 
        :type job_name: str
        :param status: **参数解释：** 异步任务的当前执行状态。 **约束限制：** 不涉及。 **取值范围：** - running: 执行中 - success: 成功 - failed: 失败 **默认取值：** 不涉及。 
        :type status: str
        :param space_id: **参数解释：** 所属 Space ID，标识该记录所属的记忆库。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type space_id: str
        :param error_code: **参数解释：** 错误码。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type error_code: str
        :param error_msg: **参数解释：** 错误信息。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type error_msg: str
        :param created_at: **参数解释：** 记录的创建时间，由系统自动生成，格式为 ISO 8601（YYYY-MM-DDTHH:mm:ssZ）。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type created_at: datetime
        :param updated_at: **参数解释：** 记录的最近更新时间，由系统自动更新，格式为 ISO 8601（YYYY-MM-DDTHH:mm:ssZ）。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type updated_at: datetime
        :param ext: 多态结构（可选类型: CoreSpaceImportJobExt, CoreSpaceExportJobExt），以宽松 object 表示。
        :type ext: dict(str, object)
        :param key_id: **参数解释：** API Key ID（与任务 ID 区分），可通过\&quot;创建 API Key\&quot;接口获取。 **取值范围：** 不涉及。 
        :type key_id: str
        :param api_key: **参数解释：** API Key 明文（仅创建时返回一次，请妥善保存）。 **取值范围：** 不涉及。 
        :type api_key: str
        """
        
        super().__init__()

        self._id = None
        self._job_name = None
        self._status = None
        self._space_id = None
        self._error_code = None
        self._error_msg = None
        self._created_at = None
        self._updated_at = None
        self._ext = None
        self._key_id = None
        self._api_key = None
        self.discriminator = None

        self.id = id
        self.job_name = job_name
        self.status = status
        if space_id is not None:
            self.space_id = space_id
        if error_code is not None:
            self.error_code = error_code
        if error_msg is not None:
            self.error_msg = error_msg
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if ext is not None:
            self.ext = ext
        if key_id is not None:
            self.key_id = key_id
        if api_key is not None:
            self.api_key = api_key

    @property
    def id(self):
        r"""Gets the id of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 异步任务 ID，唯一标识一个异步任务，可通过创建异步任务的接口返回获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The id of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 异步任务 ID，唯一标识一个异步任务，可通过创建异步任务的接口返回获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param id: The id of this ResetCoreSpaceApiKeyResponse.
        :type id: str
        """
        self._id = id

    @property
    def job_name(self):
        r"""Gets the job_name of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 异步任务名称，标识任务的类型。 **约束限制：** 不涉及。 **取值范围：** - create_space: 创建记忆库 - update_network: 更新网络配置 - import_memories: 记忆导入任务 - export_memories: 记忆导出任务 **默认取值：** 不涉及。 

        :return: The job_name of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._job_name

    @job_name.setter
    def job_name(self, job_name):
        r"""Sets the job_name of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 异步任务名称，标识任务的类型。 **约束限制：** 不涉及。 **取值范围：** - create_space: 创建记忆库 - update_network: 更新网络配置 - import_memories: 记忆导入任务 - export_memories: 记忆导出任务 **默认取值：** 不涉及。 

        :param job_name: The job_name of this ResetCoreSpaceApiKeyResponse.
        :type job_name: str
        """
        self._job_name = job_name

    @property
    def status(self):
        r"""Gets the status of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 异步任务的当前执行状态。 **约束限制：** 不涉及。 **取值范围：** - running: 执行中 - success: 成功 - failed: 失败 **默认取值：** 不涉及。 

        :return: The status of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 异步任务的当前执行状态。 **约束限制：** 不涉及。 **取值范围：** - running: 执行中 - success: 成功 - failed: 失败 **默认取值：** 不涉及。 

        :param status: The status of this ResetCoreSpaceApiKeyResponse.
        :type status: str
        """
        self._status = status

    @property
    def space_id(self):
        r"""Gets the space_id of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 所属 Space ID，标识该记录所属的记忆库。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The space_id of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._space_id

    @space_id.setter
    def space_id(self, space_id):
        r"""Sets the space_id of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 所属 Space ID，标识该记录所属的记忆库。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param space_id: The space_id of this ResetCoreSpaceApiKeyResponse.
        :type space_id: str
        """
        self._space_id = space_id

    @property
    def error_code(self):
        r"""Gets the error_code of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 错误码。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The error_code of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._error_code

    @error_code.setter
    def error_code(self, error_code):
        r"""Sets the error_code of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 错误码。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param error_code: The error_code of this ResetCoreSpaceApiKeyResponse.
        :type error_code: str
        """
        self._error_code = error_code

    @property
    def error_msg(self):
        r"""Gets the error_msg of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 错误信息。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The error_msg of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._error_msg

    @error_msg.setter
    def error_msg(self, error_msg):
        r"""Sets the error_msg of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 错误信息。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param error_msg: The error_msg of this ResetCoreSpaceApiKeyResponse.
        :type error_msg: str
        """
        self._error_msg = error_msg

    @property
    def created_at(self):
        r"""Gets the created_at of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 记录的创建时间，由系统自动生成，格式为 ISO 8601（YYYY-MM-DDTHH:mm:ssZ）。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The created_at of this ResetCoreSpaceApiKeyResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 记录的创建时间，由系统自动生成，格式为 ISO 8601（YYYY-MM-DDTHH:mm:ssZ）。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param created_at: The created_at of this ResetCoreSpaceApiKeyResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 记录的最近更新时间，由系统自动更新，格式为 ISO 8601（YYYY-MM-DDTHH:mm:ssZ）。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The updated_at of this ResetCoreSpaceApiKeyResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** 记录的最近更新时间，由系统自动更新，格式为 ISO 8601（YYYY-MM-DDTHH:mm:ssZ）。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param updated_at: The updated_at of this ResetCoreSpaceApiKeyResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def ext(self):
        r"""Gets the ext of this ResetCoreSpaceApiKeyResponse.

        多态结构（可选类型: CoreSpaceImportJobExt, CoreSpaceExportJobExt），以宽松 object 表示。

        :return: The ext of this ResetCoreSpaceApiKeyResponse.
        :rtype: dict(str, object)
        """
        return self._ext

    @ext.setter
    def ext(self, ext):
        r"""Sets the ext of this ResetCoreSpaceApiKeyResponse.

        多态结构（可选类型: CoreSpaceImportJobExt, CoreSpaceExportJobExt），以宽松 object 表示。

        :param ext: The ext of this ResetCoreSpaceApiKeyResponse.
        :type ext: dict(str, object)
        """
        self._ext = ext

    @property
    def key_id(self):
        r"""Gets the key_id of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** API Key ID（与任务 ID 区分），可通过\"创建 API Key\"接口获取。 **取值范围：** 不涉及。 

        :return: The key_id of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._key_id

    @key_id.setter
    def key_id(self, key_id):
        r"""Sets the key_id of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** API Key ID（与任务 ID 区分），可通过\"创建 API Key\"接口获取。 **取值范围：** 不涉及。 

        :param key_id: The key_id of this ResetCoreSpaceApiKeyResponse.
        :type key_id: str
        """
        self._key_id = key_id

    @property
    def api_key(self):
        r"""Gets the api_key of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** API Key 明文（仅创建时返回一次，请妥善保存）。 **取值范围：** 不涉及。 

        :return: The api_key of this ResetCoreSpaceApiKeyResponse.
        :rtype: str
        """
        return self._api_key

    @api_key.setter
    def api_key(self, api_key):
        r"""Sets the api_key of this ResetCoreSpaceApiKeyResponse.

        **参数解释：** API Key 明文（仅创建时返回一次，请妥善保存）。 **取值范围：** 不涉及。 

        :param api_key: The api_key of this ResetCoreSpaceApiKeyResponse.
        :type api_key: str
        """
        self._api_key = api_key

    def to_dict(self):
        import warnings
        warnings.warn("ResetCoreSpaceApiKeyResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ResetCoreSpaceApiKeyResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
